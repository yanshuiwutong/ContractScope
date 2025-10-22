import { createRouter, createWebHashHistory  /*createWebHistory*/} from 'vue-router'
import HomeView from '@/views/HomeView.vue'
import Intro from '@/components/Intro.vue'
import BasicKnowledge from '@/components/BasicKnowledge.vue'
import BugDetection from '@/components/BugDetection.vue'
import CrossBugDetection from '@/components/CrossBugDetection.vue'
import CasesAnalysis from '@/components/CasesAnalysis.vue'
import AttackPresentation from '@/components/AttackPresentation.vue'
import UserManual from '@/components/UserManual.vue'

const router = createRouter({
  // history: createWebHistory(import.meta.env.BASE_URL),
  history: createWebHashHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'home',
      component: HomeView,
      children: [
        {
          path: '',
          name: 'home',
          component: Intro
        },
        {
          path: 'basicKnowledge',
          name: 'basicKnowledge',
          component: BasicKnowledge
        },
        {
          path: 'bugDetection',
          name: 'bugDetection',
          component: BugDetection
        },
            {
          path: 'crossBugDetection',
          name: 'crossBugDetection',
          component: CrossBugDetection
        },
        {
          path: 'casesAnalysis',
          name: 'casesAnalysis',
          component: CasesAnalysis
        },
        {
          path: 'attackPresentation',
          name: 'attackPresentation',
          component: AttackPresentation
        },
        {
          path: 'userManual',
          name: 'userManual',
          component: UserManual
        }
      ]
    }
  ]
})

export default router
