package com.fraud.controller;

import com.fraud.model.Transaction;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.kafka.core.KafkaTemplate;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;
import java.time.Instant;
import java.util.UUID;

@RestController
@RequestMapping("/api/v1/transactions")
public class TransactionController {

    private static final String TOPIC = "raw-transactions";

    @Autowired
    private KafkaTemplate<String, Transaction> kafkaTemplate;

    @PostMapping
    public ResponseEntity<String> submitTransaction(@RequestBody Transaction transaction) {
        if (transaction.getTransactionId() == null) {
            transaction.setTransactionId(UUID.randomUUID().toString());
        }
        if (transaction.getTimestamp() == null) {
            transaction.setTimestamp(Instant.now());
        }
        
        kafkaTemplate.send(TOPIC, transaction.getTransactionId(), transaction);
        return ResponseEntity.ok("Transaction ingested: " + transaction.getTransactionId());
    }
}
