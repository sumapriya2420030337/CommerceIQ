package com.commerceiq.backend.dto;

public record PythonOrderResponse(
    boolean success,
    String order_id,
    PythonOrderData data
) {

    public record PythonOrderData(
        String product,
        String status
    ) {}

}