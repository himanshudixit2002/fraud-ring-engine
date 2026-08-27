package com.fraud.processor;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import org.apache.flink.api.common.eventtime.WatermarkStrategy;
import org.apache.flink.api.common.serialization.SimpleStringSchema;
import org.apache.flink.configuration.Configuration;
import org.apache.flink.connector.kafka.source.KafkaSource;
import org.apache.flink.connector.kafka.source.enumerator.initializer.OffsetsInitializer;
import org.apache.flink.streaming.api.environment.StreamExecutionEnvironment;
import org.apache.flink.streaming.api.functions.sink.RichSinkFunction;
import org.neo4j.driver.AuthTokens;
import org.neo4j.driver.Driver;
import org.neo4j.driver.GraphDatabase;
import org.neo4j.driver.Session;
import redis.clients.jedis.Jedis;

public class FraudStreamProcessor {

    public static void main(String[] args) throws Exception {
        StreamExecutionEnvironment env = StreamExecutionEnvironment.getExecutionEnvironment();

        KafkaSource<String> source = KafkaSource.<String>builder()
                .setBootstrapServers("kafka:29092")
                .setTopics("raw-transactions")
                .setGroupId("fraud-group")
                .setStartingOffsets(OffsetsInitializer.earliest())
                .setValueOnlyDeserializer(new SimpleStringSchema())
                .build();

        env.fromSource(source, WatermarkStrategy.noWatermarks(), "Kafka Source")
           .addSink(new GraphAndFeatureSink());

        env.execute("Fraud Stream Processor");
    }

    public static class GraphAndFeatureSink extends RichSinkFunction<String> {
        private transient Driver neo4jDriver;
        private transient Jedis jedis;
        private transient ObjectMapper mapper;

        @Override
        public void open(Configuration parameters) throws Exception {
            neo4jDriver = GraphDatabase.driver("bolt://memgraph:7687", AuthTokens.none());
            jedis = new Jedis("redis", 6379);
            mapper = new ObjectMapper();
        }

        @Override
        public void close() throws Exception {
            if (neo4jDriver != null) {
                neo4jDriver.close();
            }
            if (jedis != null) {
                jedis.close();
            }
        }

        @Override
        public void invoke(String value, Context context) throws Exception {
            JsonNode tx = mapper.readTree(value);
            String txId = tx.get("transactionId").asText();
            String userId = tx.get("userId").asText();
            String cardId = tx.get("cardId").asText();
            double amount = tx.get("amount").asDouble();

            // 1. Update rolling frequency counter in Redis
            String userKey = "user_tx_count:" + userId;
            jedis.incr(userKey);
            jedis.expire(userKey, 3600); // 1 hour rolling window approximation

            // 2. Connect to Memgraph via Cypher queries
            try (Session session = neo4jDriver.session()) {
                String cypher = "MERGE (u:User {id: $userId}) " +
                                "MERGE (c:Card {id: $cardId}) " +
                                "CREATE (u)-[r:TRANSACTS {txId: $txId, amount: $amount}]->(c)";
                session.run(cypher, org.neo4j.driver.Values.parameters(
                        "userId", userId,
                        "cardId", cardId,
                        "txId", txId,
                        "amount", amount
                ));
            }
        }
    }
}
