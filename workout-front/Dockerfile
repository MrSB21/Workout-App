# FROM node:20.11.1-alpine3.19 AS build

# WORKDIR /app

# COPY package*.json ./

# RUN npm install

# COPY . .

# RUN npm run build

# FROM nginx:1.25.4-alpine3.18

# COPY ./nginx.conf /etc/nginx/conf.d/default.conf
# COPY --from=build /app/dist /var/www/html/

# EXPOSE 3000

# ENTRYPOINT ["nginx", "-g", "daemon off;"]


# Use a Node.js base image for development
FROM node:20-alpine

# Set the working directory
WORKDIR /app

# Copy package files and install dependencies
COPY package.json package-lock.json ./
RUN npm ci

# Copy the rest of the application
COPY . .

# Expose the port Vite runs on (default is 5173)
EXPOSE 5173

# Command to start the Vite development server
CMD ["npm", "run", "dev"]