import type { Site, SocialObjects } from "./types";

export const SITE: Site = {
  website: "https://opsbug.com/", // replace this with your deployed domain
  author: "Vik Dhillon",
  desc: "Personal Blog",
  title: "Vik Dhillon",
  ogImage: "astropaper-og.jpg",
  lightAndDarkMode: true,
  postPerPage: 3,
  scheduledPostMargin: 15 * 60 * 1000, // 15 minutes
};

export const GISCUS = {
  repo: "dhillonv10/dhillonv10.github.io",
  repoId: "R_kgDOMAmurA",
  category: "Blog Comments",
  categoryId: "DIC_kwDOMAmurM4DKyOA",
};

// The post lists on the home page, in the order they appear. Tag a post in its
// frontmatter with `type:` and it is listed under that section:
//   type: feature    -> Machina ex Machina: GRAFT and weight-space programming
//   type: plato      -> Plato's Keyring: work that follows up Plato's Key
//   type: benchmark  -> Proving Ground: benchmarks and where to trust a model
//   type: note       -> Brief Notes (the default when `type` is omitted)
export const SECTIONS = {
  feature: {
    title: "Machina ex Machina",
    blurb: "GRAFTs and weight-space programming",
  },
  plato: {
    title: "Plato's Keyring",
    blurb: "Follow-ups to Hazy Research's Plato's Key",
  },
  benchmark: {
    title: "Proving Ground",
    blurb: "Benchmarks, and where a model can be trusted",
  },
  note: {
    title: "Brief Notes",
    blurb: "",
  },
} as const;
export const SECTION_ORDER = ["feature", "plato", "benchmark", "note"] as const;

export const LOCALE = {
  lang: "en", // html lang code. Set this empty and default will be "en"
  langTag: ["en-EN"], // BCP 47 Language Tags. Set this empty [] to use the environment default
} as const;

export const LOGO_IMAGE = {
  enable: false,
  svg: true,
  width: 216,
  height: 46,
};

export const SOCIALS: SocialObjects = [
  {
    name: "Github",
    href: "https://github.com/dhillonv10",
    linkTitle: ` ${SITE.title} on Github`,
    active: true,
  },
  {
    name: "Twitter",
    href: "https://twitter.com/opsbug",
    linkTitle: `${SITE.title} on Twitter`,
    active: true,
  },
  {
    name: "Mail",
    href: "mailto:hi@opsbug.com",
    linkTitle: `Send an email to hi@opsbug.com`,
    active: true,
  },
];
