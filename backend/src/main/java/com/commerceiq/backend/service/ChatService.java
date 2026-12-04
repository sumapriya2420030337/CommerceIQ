package com.commerceiq.backend.service;

import java.time.Duration;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

import org.springframework.http.HttpStatus;
import org.springframework.stereotype.Service;
import org.springframework.web.reactive.function.client.WebClient;
import org.springframework.web.reactive.function.client.WebClientRequestException;
import org.springframework.web.reactive.function.client.WebClientResponseException;
import org.springframework.web.server.ResponseStatusException;

import com.commerceiq.backend.dto.AIQueryRequest;
import com.commerceiq.backend.dto.AIQueryResponse;
import com.commerceiq.backend.dto.ChatResponse;
import com.commerceiq.backend.dto.PythonOrderResponse;

@Service
public class ChatService {

    private final WebClient pythonClient;

    public ChatService(WebClient pythonWebClient) {

        this.pythonClient = pythonWebClient;

    }

    // Extract order ID from customer message

    private String extractOrderId(String message) {

        Pattern pattern = Pattern.compile(
            "\\bA\\d{4}\\b",
            Pattern.CASE_INSENSITIVE
        );

        Matcher matcher = pattern.matcher(message);

        if (matcher.find()) {

            return matcher.group().toUpperCase();

        }

        return null;

    }

    // Main chat processing method

    public ChatResponse processMessage(

        String message,

        String requestId

    ) {

        try {

            // STEP 1: Call Python AI service

            AIQueryResponse aiResponse = pythonClient
                .post()
                .uri("/ai/query")
                .header("X-Request-ID", requestId)
                .bodyValue(new AIQueryRequest(message))
                .retrieve()
                .bodyToMono(AIQueryResponse.class)
                .block(Duration.ofSeconds(10));


            if (aiResponse == null) {

                throw new ResponseStatusException(
                    HttpStatus.BAD_GATEWAY,
                    "AI service returned an empty response"
                );

            }


            // STEP 2: Extract order ID

            String orderId = extractOrderId(message);

            ChatResponse.OrderDetails order = null;


            // STEP 3: Call Python order service

            if (orderId != null) {

                PythonOrderResponse orderResponse = pythonClient
                    .get()
                    .uri("/orders/{orderId}", orderId)
                    .header("X-Request-ID", requestId)
                    .retrieve()
                    .bodyToMono(PythonOrderResponse.class)
                    .block(Duration.ofSeconds(10));


                if (orderResponse != null
                    && orderResponse.success()
                    && orderResponse.data() != null) {

                    order = new ChatResponse.OrderDetails(

                        orderResponse.order_id(),

                        orderResponse.data().product(),

                        orderResponse.data().status()

                    );

                }

            }


            // STEP 4: Map policy evidence

            ChatResponse.Evidence evidence = null;

            if (aiResponse.evidence() != null) {

                evidence = new ChatResponse.Evidence(

                    aiResponse.evidence().source(),

                    aiResponse.evidence().section(),

                    aiResponse.evidence().text()

                );

            }


            // STEP 5: Determine approval state

            String approvalStatus = null;

            if ("return".equals(aiResponse.intent())
                || "refund".equals(aiResponse.intent())) {

                approvalStatus = "pending";

            }


            // STEP 6: Return final response to React

            return new ChatResponse(

                requestId,

                aiResponse.intent(),

                aiResponse.answer(),

                order,

                evidence,

                approvalStatus

            );

        }

        catch (WebClientResponseException exception) {

            throw new ResponseStatusException(

                HttpStatus.BAD_GATEWAY,

                "Python service returned HTTP "
                    + exception.getStatusCode().value()

            );

        }

        catch (WebClientRequestException exception) {

            throw new ResponseStatusException(

                HttpStatus.SERVICE_UNAVAILABLE,

                "Cannot connect to Python service"

            );

        }

    }
}

