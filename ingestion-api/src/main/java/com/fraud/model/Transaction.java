package com.fraud.model;

import lombok.Data;
import java.math.BigDecimal;
import java.time.Instant;

@Data
public class Transaction {
    private String transactionId;
    private String userId;
    private String cardId;
    private String merchantId;
    private BigDecimal amount;
    private Instant timestamp;
}
