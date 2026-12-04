
# ==========================================
# STAGE 1: BUILD SPRING BOOT APPLICATION
# ==========================================

FROM maven:3.10.2-eclipse-temurin-25 AS build

WORKDIR /app

# Copy Maven configuration
COPY pom.xml .

# Copy Java source code
COPY src ./src

# Build executable Spring Boot JAR
RUN mvn -B -DskipTests clean package


# ==========================================
# STAGE 2: RUN SPRING BOOT APPLICATION
# ==========================================

FROM eclipse-temurin:25.0.5_8-jre

WORKDIR /app

# Copy generated JAR from build stage
COPY --from=build /app/target/*.jar app.jar

# Expose Spring Boot port
EXPOSE 8080

# Start Java application
ENTRYPOINT ["java", "-jar", "app.jar"]
