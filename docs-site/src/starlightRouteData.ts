// The logo in the header leads back to the skill library, not to the docs' own front page.
import { defineRouteMiddleware } from '@astrojs/starlight/route-data';

export const onRequest = defineRouteMiddleware((context) => {
  context.locals.starlightRoute.siteTitleHref = 'https://besci-skills.ai/';
});
