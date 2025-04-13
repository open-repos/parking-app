# Build stage
FROM node:22.14.0 AS build-stage
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
RUN npm run build

# Production stage
FROM nginx:stable-alpine AS production-stage
COPY --from=build-stage /app/dist /usr/share/nginx/html
# Optionnel : Copier une configuration Nginx spécifique si besoin (voir exemple frontend/nginx/default.template.conf)
# COPY ./nginx/default.conf /etc/nginx/conf.d/default.conf