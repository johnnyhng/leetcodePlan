# Stage 1: Install dependencies
FROM node:20-alpine AS deps
WORKDIR /app

# Copy package.json and lockfile
COPY frontend/package.json frontend/pnpm-lock.yaml* ./
# pnpm-lock.yaml might not exist, so we handle that

# Install pnpm and dependencies
RUN corepack enable && pnpm i

# Stage 2: Build the application
FROM node:20-alpine AS build
WORKDIR /app

# Copy dependencies from the 'deps' stage
COPY --from=deps /app/node_modules ./node_modules
# Copy the rest of the frontend application code
COPY frontend ./

# Build the Next.js application
RUN corepack enable && pnpm add @next/swc-linux-x64-musl && pnpm build

# Stage 3: Production image
FROM node:20-alpine AS run
WORKDIR /app

# Set environment variables
ENV NODE_ENV=production PORT=3000

# Copy built assets from the 'build' stage
COPY --from=build /app/.next/standalone ./
COPY --from=build /app/.next/static ./.next/static
COPY --from=build /app/public ./public

# Expose the port the app runs on
EXPOSE 3000

# Start the application
CMD ["node", "server.js"]
