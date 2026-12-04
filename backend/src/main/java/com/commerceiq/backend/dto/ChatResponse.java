package com.commerceiq.backend.dto;

public record ChatResponse(

    String requestId,

    String intent,

    String answer,

    OrderDetails order,

    Evidence evidence,

    String approvalStatus

) {

    public record OrderDetails(
        String id,
        String product,
        String status
    ) {}

    public record Evidence(
        String source,
        String section,
        String text
    ) {}

}