
package com.commerceiq.backend.client;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.web.reactive.function.client.WebClient;

@Configuration
public class PythonClientConfig {

    @Bean
    public WebClient.Builder webClientBuilder() {
        return WebClient.builder();
    }

    @Bean
    public WebClient pythonWebClient(
            WebClient.Builder webClientBuilder,
            @Value("${python.service.base-url}") String baseUrl) {

        return webClientBuilder
                .baseUrl(baseUrl)
                .build();
    }
}
