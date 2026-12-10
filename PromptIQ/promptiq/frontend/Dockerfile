FROM node:20-alpine
WORKDIR /app
COPY package.json .
RUN npm install
COPY . .
ENV API_URL=http://api:8000
EXPOSE 5173
CMD ["npm", "run", "dev"]
