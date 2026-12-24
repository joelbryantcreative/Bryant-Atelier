import visibleProjects from "./visibleProjects.js";
// Projects with a reels-only page at /work/<slug>/social/.
export default visibleProjects.filter((p) => p.socialCuts && p.socialCuts.length);
