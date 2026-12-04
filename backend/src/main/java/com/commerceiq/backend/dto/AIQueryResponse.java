package com.commerceiq.backend.dto;

public record AIQueryResponse(
    String intent,
    String answer,
    Evidence evidence
) {

    public record Evidence(
        String source,
        String section,
        String text
    ) {}

}