package com.commerceiq.backend.controller;

import java.util.UUID;

import jakarta.validation.Valid;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import com.commerceiq.backend.dto.ChatRequest;
import com.commerceiq.backend.dto.ChatResponse;
import com.commerceiq.backend.service.ChatService;

@RestController
@RequestMapping("/api")
@CrossOrigin(origins = "http://localhost:5173")
public class ChatController {

    private final ChatService chatService;

    public ChatController(ChatService chatService) {

        this.chatService = chatService;

    }

    @PostMapping("/chat")
    public ResponseEntity<ChatResponse> chat(

        @Valid @RequestBody ChatRequest request,

        @RequestHeader(
            value = "X-Request-ID",
            required = false
        ) String incomingRequestId

    ) {

        // Generate request ID if not provided

        String requestId = incomingRequestId;

        if (requestId == null || requestId.isBlank()) {

            requestId = UUID.randomUUID().toString();

        }

        ChatResponse response = chatService.processMessage(

            request.message(),

            requestId

        );

        return ResponseEntity.ok()

            .header("X-Request-ID", requestId)

            .body(response);

    }

}