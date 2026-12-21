import { defineConfig } from 'astro/config';
// SITE_URL defaults to https://rendercost.com. Do not deploy until the owner buys the domain and approves a launch.
export default defineConfig({
  site: process.env.SITE_URL || 'https://rendercost.com',
  trailingSlash: 'always',
  build: { format: 'directory' },
});
