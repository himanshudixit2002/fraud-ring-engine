FROM maven:3.8.7-eclipse-temurin-11 AS build
WORKDIR /app
COPY pom.xml .
COPY src ./src
RUN mvn clean package -DskipTests

# We will use this image just to build and then submit the job to Flink JobManager
FROM flink:1.17
WORKDIR /app
COPY --from=build /app/target/stream-processor-1.0-SNAPSHOT.jar app.jar
# The command waits for jobmanager to be up and then submits the job
CMD ["flink", "run", "-m", "jobmanager:8081", "/app/app.jar"]
