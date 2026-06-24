package com.fraud.model;

import lombok.Data;
import java.math.BigDecimal;
import java.time.Instant;

@Data
public class Transaction {
    private String transactionId;
    private String userId;
