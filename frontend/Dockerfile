# frontend/Dockerfile
FROM node:20-alpine

WORKDIR /app

# deps
COPY nextjs-app/package*.json ./
RUN npm install

# source & build
COPY nextjs-app .
RUN npm run build

EXPOSE 3000
CMD ["npm", "start"]