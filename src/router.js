import { createRouter, createWebHistory } from "vue-router";
import HomePage from "./components/HomePage.vue";
import NotFound from "./components/NotFound.vue";
import { STUDIES } from "./case-studies";

const routes = [
  { path: "/", name: "HomePage", component: HomePage },
  { path: "/p/:slug", name: "CaseStudy", component: () => import("./components/CaseStudy.vue") },
  { path: "/Snowflake", name: "Snowflake", component: () => import("./components/SnowFlake.vue") },
  { path: "/MouseJiggler", name: "MouseJiggler", component: () => import("./components/MouseJiggler.vue") },
  // Retired pages - superseded by the portfolio home / case studies.
  { path: "/Avarice", redirect: "/" },
  { path: "/OneWayFly", redirect: "/" },
  { path: "/GodotGame", redirect: "/" },
  { path: "/GoldRush", redirect: "/" },
  { path: "/CoinAlert", redirect: "/" },
  { path: "/ProjectZomboid", redirect: "/" },
  { path: "/:pathMatch(.*)*", name: "NotFound", component: NotFound },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior() {
    return { top: 0 };
  },
});

// Every tab is signed with the real name; "Bobagi" is only the games label.
const SITE_TITLE = "Gustavo Perin · Software Engineer";
const PAGE_TITLES = { Snowflake: "Snowflake Proxy", MouseJiggler: "Mouse Jiggler", NotFound: "404" };
router.afterEach((to) => {
  const study = to.name === "CaseStudy" && STUDIES[to.params.slug];
  const page = study ? study.name : PAGE_TITLES[to.name];
  document.title = page ? `${page} · Gustavo Perin` : SITE_TITLE;
});

export default router;
