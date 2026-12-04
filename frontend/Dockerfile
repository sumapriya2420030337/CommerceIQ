
# ==========================================
# STAGE 1: BUILD REACT APPLICATION
# ==========================================

FROM node:22-alpine AS build

WORKDIR /app

# Copy package configuration
COPY package*.json ./

# Install dependencies
RUN npm ci

# Copy React source code
COPY . .

# Create optimized production build
RUN npm run build


# ==========================================
# STAGE 2: SERVE WITH NGINX
# ==========================================

FROM nginx:alpine

# Copy production files
COPY --from=build /app/dist /usr/share/nginx/html

# Configure Nginx
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Expose Nginx port
EXPOSE 80

# Start Nginx
CMD ["nginx", "-g", "daemon off;"]
