FROM node:18-alpine

WORKDIR /app

COPY package*.json ./
RUN npm install

COPY . .

EXPOSE 80
# Uses Vite's preview to serve built files, or just run dev for hackathon purposes
# We will use dev mode to allow easy modifications during the hackathon
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0", "--port", "80"]
