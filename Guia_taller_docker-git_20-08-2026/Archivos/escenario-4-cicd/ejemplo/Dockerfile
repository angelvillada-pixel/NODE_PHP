FROM node:18-alpine
WORKDIR /app
COPY src/package*.json ./
RUN npm install --production
COPY src/ ./
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD node healthcheck.js
EXPOSE 3000
CMD ["node", "server.js"]
