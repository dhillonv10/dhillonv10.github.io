import { SITE } from "@config";
import { defineCollection, z } from "astro:content";

const blog = defineCollection({
  type: "content",
  schema: ({ image }) =>
    z.object({
      author: z.string().default(SITE.author),
      pubDatetime: z.date(),
      // Scheduled posts: the post is left out of the site (page, lists, RSS, search)
      // until this time, and shows this time as its date. It goes live at the first
      // build after it, which a scheduled rebuild triggers (see .github/workflows).
      publishAfter: z.date().optional(),
      modDatetime: z.date().optional().nullable(),
      title: z.string(),
      subtitle: z.string().optional(),
      takeaways: z.array(z.string()).optional(),
      // Which home-page section a post is listed under (see SECTIONS in config.ts).
      // "feature" = Machina ex Machina, "plato" = Plato's Keyring, "benchmark" =
      // Proving Ground, "note" = Brief Notes (the default).
      type: z.enum(["feature", "plato", "benchmark", "note"]).optional(),
      featured: z.boolean().optional(), // older spelling of `type: feature`
      // optional image shown beside the post when it is the home page's lead feature
      cover: z.string().optional(),
      draft: z.boolean().optional(),
      tags: z.array(z.string()).default([]),
      ogImage: image()
        .refine(img => img.width >= 1200 && img.height >= 630, {
          message: "OpenGraph image must be at least 1200 X 630 pixels!",
        })
        .or(z.string())
        .optional(),
      description: z.string(),
      canonicalURL: z.string().optional(),
    }),
});

export const collections = { blog };
