# Next.js Skills and Knowledge Base

## Overview
Next.js is a popular React-based framework for building production-ready web applications. It offers features like server-side rendering (SSR), static site generation (SSG), and client-side rendering (CSR) with a simple project setup.

## Key Features
- **Server-Side Rendering (SSR)**: Renders pages on the server and sends fully formed HTML to the client
- **Static Site Generation (SSG)**: Pre-builds pages at build time for optimal performance
- **Incremental Static Regeneration (ISR)**: Updates static pages after deployment
- **Client-Side Rendering (CSR)**: Traditional React rendering for dynamic content
- **File-based Routing System**: Automatic routing based on the file system structure
- **API Routes**: Serverless functions within the same project
- **Built-in CSS and Sass Support**: Easy styling with module support
- **Automatic Code Splitting**: Optimizes loading for faster page loads
- **Image Optimization**: Built-in image component and optimization
- **Fast Refresh**: Enhanced developer experience with instant updates

## Project Structure
```
my-nextjs-app/
├── node_modules/
├── pages/
│   ├── api/
│   ├── _app.js
│   ├── _document.js
│   └── index.js
├── public/
├── styles/
├── package.json
└── ...
```

## Routing
- Pages are created by adding files to the `pages` directory
- Dynamic routes use bracket notation: `[id].js`
- Nested routes are created with folders: `blog/[slug].js`

## Data Fetching Methods
- `getStaticProps`: For static generation
- `getStaticPaths`: For dynamic static generation
- `getServerSideProps`: For server-side rendering
- `fetch` API: For client-side data fetching

## Best Practices
- Use dynamic imports for code splitting
- Leverage Next.js Image component for optimization
- Implement proper error handling with custom Error pages
- Use environment variables for configuration
- Follow SEO best practices with Head component
- Optimize performance with lazy loading

## Common Commands
- `npm run dev`: Start development server
- `npm run build`: Build for production
- `npm start`: Start production server

## Environment Variables
- Use `.env.local` for sensitive data
- Prefix public variables with `NEXT_PUBLIC_`
- Differentiate between client and server environments

## Deployment
- Optimized for platforms like Vercel, Netlify, and traditional hosting
- Supports Docker deployments
- Zero-config deployment on Vercel