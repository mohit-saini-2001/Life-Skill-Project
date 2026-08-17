import { defineStore } from "pinia";
import { useUserStore } from "./userStore";

export const useCourseStore = defineStore("course", {
  state: () => ({
    userCourseData: {},
    courseConfigs: {
      financial: {
        title: 'Financial Literacy',
        description: 'Learn essential financial skills to manage money effectively, understand budgeting, saving, and making smart financial decisions for your future.',
        icon: 'ri-money-dollar-circle-line',
        iconBg: 'bg-green-100',
        iconColor: 'text-green-500',
        learningObjectives: [
          { id: 1, title: 'Understand Financial Risk and Reward', description: 'Learn the basics of risk and reward in financial decisions and investments.', checked: false, lessonId: 1 },
          { id: 2, title: 'Master Savings Goals', description: 'Develop skills to set realistic savings goals and create strategies to achieve them.', checked: false, lessonId: 2 },
          { id: 3, title: 'Comprehend Compound Interest', description: 'Understand how compound interest works and its power in long-term financial growth.', checked: false, lessonId: 3 },
          { id: 4, title: 'Grasp Inflation Concepts', description: 'Learn what inflation is and how it affects your money and purchasing power over time.', checked: false, lessonId: 4 },
          { id: 5, title: 'Build Effective Saving Habits', description: 'Develop practical strategies and habits for saving money consistently.', checked: false, lessonId: 5 },
          { id: 6, title: 'Learn Money-Making Strategies', description: 'Discover various legitimate ways to earn and make money as a young person.', checked: false, lessonId: 6 },
          { id: 7, title: 'Understand Credit Cards', description: 'Learn the basics of credit cards, their benefits, risks, and responsible usage.', checked: false, lessonId: 7 },
          { id: 8, title: 'Decode Payslips and Income', description: 'Understand how to read payslips and comprehend various components of income.', checked: false, lessonId: 8 },
          { id: 9, title: 'Master Money Management', description: 'Develop comprehensive money management skills and financial responsibility.', checked: false, lessonId: 9 },
          { id: 10, title: 'Navigate Advanced Credit Concepts', description: 'Understand advanced credit card concepts and build strong financial literacy foundation.', checked: false, lessonId: 10 },
        ],
        lessons: [
          { id: 1, title: 'Lesson 1: Financial Risk and Reward', description: 'What is risk and reward? Understanding the basics of financial risk and reward concepts for kids.', duration: 4, progress: 0, status: 'unlocked', videoUrl: 'https://youtu.be/J0GVg3-2rUY?si=kF_wpOwES1A0DqI2', views: '43K views', channel: 'LearningMole' },
          { id: 2, title: 'Lesson 2: Savings Goals', description: 'What are savings goals? Learn about setting and achieving financial savings goals.', duration: 3, progress: 0, status: 'locked', videoUrl: 'https://youtu.be/v-mlEQ7KW5Q?si=HpGpopC00w7haIFC', views: '95K views', channel: 'LearningMole' },
          { id: 3, title: 'Lesson 3: Compound Interest', description: 'What is compound interest? Understanding how compound interest works for kids.', duration: 5, progress: 0, status: 'locked', videoUrl: 'https://youtu.be/d-mKp1qZjek?si=veVJ4KYSkwFhlIJQ', views: '61K views', channel: 'LearningMole' },
          { id: 4, title: 'Lesson 4: Understanding Inflation', description: 'What is inflation for kids? Learn about financial education and inflation concepts.', duration: 6, progress: 0, status: 'locked', videoUrl: 'https://youtu.be/3I81-P_lwvw?si=zwVAVHqsd6abtxIh', views: '56K views', channel: 'LearningMole' },
          { id: 5, title: 'Lesson 5: How to Save Money', description: 'Financial literacy for kids - practical tips on how to help kids save money effectively.', duration: 5, progress: 0, status: 'locked', videoUrl: 'https://youtu.be/QQgOJoZduRc?si=ZPel8aooE7H9yjmy', views: '162K views', channel: 'LearningMole' },
          { id: 6, title: 'Lesson 6: Making Money Tips', description: 'How to make money tips - financial education covering various ways kids can earn money.', duration: 3, progress: 0, status: 'locked', videoUrl: 'https://youtu.be/XHwcbRjWEds?si=wiidTepk6dWm1Z_e', views: '403K views', channel: 'LearningMole' },
          { id: 7, title: 'Lesson 7: Understanding Credit Cards', description: 'What is a credit card? Financial literacy for kids explaining credit card basics.', duration: 3, progress: 0, status: 'locked', videoUrl: 'https://youtu.be/Z0cbjc54kjI?si=cPVrtNOYQghWFPIm', views: '89K views', channel: 'LearningMole' },
          { id: 8, title: 'Lesson 8: What is a Payslip?', description: 'Financial literacy for kids - understanding payslips and financial education basics.', duration: 3, progress: 0, status: 'locked', videoUrl: 'https://youtu.be/a5Qu1YN43P8?si=rgM05b6KE26oWlW6', views: '11K views', channel: 'LearningMole' },
          { id: 9, title: 'Lesson 9: Teaching Kids About Money', description: 'Comprehensive financial literacy for kids covering finance basics and money management.', duration: 4, progress: 0, status: 'locked', videoUrl: 'https://youtu.be/VxmTTvGezro?si=J89jHjovy5R504Ng', views: '140K views', channel: 'LearningMole' },
          { id: 10, title: 'Lesson 10: Advanced Credit Card Concepts', description: 'Advanced financial education for kids about credit cards and financial literacy.', duration: 4, progress: 0, status: 'locked', videoUrl: 'https://youtu.be/j2ldtNxzE38?si=gu0W2c9pze5bgOJi', views: '34K views', channel: 'LearningMole' },
        ],
        achievements: [
          { name: 'First Steps', icon: 'ri-trophy-line', unlocked: false },
          { name: 'Saver', icon: 'ri-funds-line', unlocked: false },
          { name: 'Interest Expert', icon: 'ri-line-chart-line', unlocked: false },
          { name: 'Money Maker', icon: 'ri-shopping-cart-line', unlocked: false },
          { name: 'Credit Wise', icon: 'ri-bank-line', unlocked: false },
          { name: 'Financial Master', icon: 'ri-calendar-check-line', unlocked: false },
        ]
      },
      communication: {
        title: 'Social Emotional Learning',
        description: 'Develop essential social and emotional skills for better mental health, communication, and personal relationships.',
        icon: 'ri-heart-3-line',
        iconBg: 'bg-pink-100',
        iconColor: 'text-pink-500',
        learningObjectives: [
          { id: 1, title: 'Master Social Anxiety Management', description: 'Learn tips and coping skills to manage social anxiety effectively using courage ladder techniques.', checked: false, lessonId: 1 },
          { id: 2, title: 'Build Resilience Skills', description: 'Develop 12 resilience building coping skills to handle challenges and setbacks.', checked: false, lessonId: 2 },
          { id: 3, title: 'Practice Anxiety Relief Techniques', description: 'Master 10 anxiety coping skills and 5-minute techniques to calm down effectively.', checked: false, lessonId: 3 },
          { id: 4, title: 'Understand CBT Thought Patterns', description: 'Learn cognitive behavioral therapy thought-choosing techniques for better mental health.', checked: false, lessonId: 4 },
          { id: 5, title: 'Recognize Cognitive Distortions', description: 'Identify and overcome automatic negative thoughts (ANTs) and thinking traps.', checked: false, lessonId: 5 },
          { id: 6, title: 'Apply CBT Triangle Concepts', description: 'Understand the relationship between thoughts, feelings, and actions in CBT.', checked: false, lessonId: 6 },
          { id: 7, title: 'Master CBT Tools', description: 'Learn and apply Catch, Check, Change CBT tools for better emotional regulation.', checked: false, lessonId: 7 },
          { id: 8, title: 'Cope with Grief and Loss', description: 'Develop healthy coping skills for grief, loss, and bereavement situations.', checked: false, lessonId: 8 },
          { id: 9, title: 'Manage Test Anxiety', description: 'Learn effective strategies, tips, and affirmations for managing test anxiety.', checked: false, lessonId: 9 },
          { id: 10, title: 'Practice Self-Care', description: 'Understand how to take care of your body, mind, and feelings through self-care practices.', checked: false, lessonId: 10 },
        ],
        lessons: [
          { id: 1, title: 'Social Anxiety for Kids and Teens', description: 'Tips and Coping Skills | Courage Ladder', duration: 5, progress: 0, status: 'unlocked', videoUrl: 'https://www.youtube.com/watch?v=BmX6GXDvlLM&list=PLri5-TQXBuZ0e-NKfvQpSiWYIg9ehx2v3&index=1', views: '1.3K views', channel: 'Mental Health Center Kids' },
          { id: 2, title: 'Resilience for Kids', description: 'How to Build Resilience in Students | 12 Resilience Building Coping Skills', duration: 5, progress: 0, status: 'locked', videoUrl: 'https://www.youtube.com/watch?v=EwgbUS87DTI&list=PLri5-TQXBuZ0e-NKfvQpSiWYIg9ehx2v3&index=2', views: '5.4K views', channel: 'Mental Health Center Kids' },
          { id: 3, title: 'Anxiety Relief Exercises', description: '10 Anxiety Coping Skills for Kids | 5-minute Techniques to Calm Down', duration: 5, progress: 0, status: 'locked', videoUrl: 'https://www.youtube.com/watch?v=uiKtq1Q3Cwg&list=PLri5-TQXBuZ0e-NKfvQpSiWYIg9ehx2v3&index=4', views: '9.1K views', channel: 'Mental Health Center Kids' },
          { id: 4, title: 'CBT Thought-Choosing Journey', description: 'Social Emotional Learning for Kids | FREE Companion Workbook!', duration: 3, progress: 0, status: 'locked', videoUrl: 'https://www.youtube.com/watch?v=2GWw6MSqCCY&list=PLri5-TQXBuZ0e-NKfvQpSiWYIg9ehx2v3&index=4', views: '4.2K views', channel: 'Mental Health Center Kids' },
          { id: 5, title: 'Cognitive Distortions for Kids', description: 'Automatic Negative Thoughts (ANTs) | Thinking Traps - CBT for Kids', duration: 5, progress: 0, status: 'locked', videoUrl: 'https://www.youtube.com/watch?v=s1F7LWfVnAM&list=PLri5-TQXBuZ0e-NKfvQpSiWYIg9ehx2v3&index=5', views: '17K views', channel: 'Mental Health Center Kids' },
          { id: 6, title: 'The Cognitive (CBT) Triangle', description: 'Cognitive Behavioral Therapy for Kids | Thoughts, Feelings, Actions', duration: 4, progress: 0, status: 'locked', videoUrl: 'https://www.youtube.com/watch?v=5sS89MbOjjw&list=PLri5-TQXBuZ0e-NKfvQpSiWYIg9ehx2v3&index=6', views: '37K views', channel: 'Mental Health Center Kids' },
          { id: 7, title: 'Cognitive Behavioral Therapy For Kids', description: 'What Is CBT? | CBT Tools - Catch, Check, Change', duration: 5, progress: 0, status: 'locked', videoUrl: 'https://www.youtube.com/watch?v=SiH6UnoujNc&list=PLri5-TQXBuZ0e-NKfvQpSiWYIg9ehx2v3&index=7', views: '16K views', channel: 'Mental Health Center Kids' },
          { id: 8, title: 'Ways To Cope With Grief for Kids', description: 'Coping Skills for Grief and Loss | Bereavement for Kids and Teens', duration: 5, progress: 0, status: 'locked', videoUrl: 'https://www.youtube.com/watch?v=F5lN1ZXU_Q0&list=PLri5-TQXBuZ0e-NKfvQpSiWYIg9ehx2v3&index=8', views: '6.2K views', channel: 'Mental Health Center Kids' },
          { id: 9, title: 'Test Anxiety Strategies For Kids', description: 'Tips-Coping Skills-Affirmations-Elementary-Middle School Students', duration: 5, progress: 0, status: 'locked', videoUrl: 'https://www.youtube.com/watch?v=E44XnVP7g18&list=PLri5-TQXBuZ0e-NKfvQpSiWYIg9ehx2v3&index=9', views: '38K views', channel: 'Mental Health Center Kids' },
          { id: 10, title: 'Self-Care For Kids', description: 'A Guide to Taking Care of Your Body, Mind, and Feelings | Self Care Tips', duration: 5, progress: 0, status: 'locked', videoUrl: 'https://www.youtube.com/watch?v=6t_Elb_OcQY&list=PLri5-TQXBuZ0e-NKfvQpSiWYIg9ehx2v3&index=10', views: '50K views', channel: 'Mental Health Center Kids' },
        ],
        achievements: [
          { name: 'Anxiety Helper', icon: 'ri-heart-line', unlocked: false },
          { name: 'Resilient Mind', icon: 'ri-shield-line', unlocked: false },
          { name: 'CBT Expert', icon: 'ri-brain-line', unlocked: false },
          { name: 'Emotion Master', icon: 'ri-emotion-line', unlocked: false },
          { name: 'Self-Care Pro', icon: 'ri-leaf-line', unlocked: false },
          { name: 'Mental Health Champion', icon: 'ri-medal-line', unlocked: false },
        ]
      }
    }
  }),

  getters: {
    currentUserData: (state) => {
      const userStore = useUserStore();
      const userId = userStore.userId;
      if (!userId) return null;
      return state.userCourseData[userId] || null;
    },

    getCurrentCourseData: (state) => (courseType) => {
      const userStore = useUserStore();
      const userId = userStore.userId;
      if (!userId || !state.userCourseData[userId] || !state.userCourseData[userId][courseType]) return null;
      return state.userCourseData[userId][courseType];
    },

    getCourseConfig: (state) => (courseType) => {
      return state.courseConfigs[courseType] || null;
    },

    learningObjectives: (state) => (courseType) => {
      const userStore = useUserStore();
      const userId = userStore.userId;
      if (!userId || !state.userCourseData[userId] || !state.userCourseData[userId][courseType]) return [];
      return state.userCourseData[userId][courseType].learningObjectives || [];
    },

    lessons: (state) => (courseType) => {
      const userStore = useUserStore();
      const userId = userStore.userId;
      if (!userId || !state.userCourseData[userId] || !state.userCourseData[userId][courseType]) return [];
      return state.userCourseData[userId][courseType].lessons || [];
    },

    userNotes: (state) => (courseType) => {
      const userStore = useUserStore();
      const userId = userStore.userId;
      if (!userId || !state.userCourseData[userId] || !state.userCourseData[userId][courseType]) return [];
      return state.userCourseData[userId][courseType].notes || [];
    },

    lessonNotes: (state) => (courseType, lessonId) => {
      const userStore = useUserStore();
      const userId = userStore.userId;
      if (!userId || !state.userCourseData[userId] || !state.userCourseData[userId][courseType]) return [];

      const lessonNotes = state.userCourseData[userId][courseType].lessonNotes || {};
      return lessonNotes[lessonId] || [];
    },

    achievements: (state) => (courseType) => {
      const userStore = useUserStore();
      const userId = userStore.userId;
      if (!userId || !state.userCourseData[userId] || !state.userCourseData[userId][courseType]) return [];
      return state.userCourseData[userId][courseType].achievements || [];
    },

    overallProgress: (state) => (courseType) => {
      const userStore = useUserStore();
      const userId = userStore.userId;
      if (!userId || !state.userCourseData[userId] || !state.userCourseData[userId][courseType]) return 0;

      const lessons = state.userCourseData[userId][courseType].lessons || [];
      if (lessons.length === 0) return 0;

      const totalProgress = lessons.reduce((sum, lesson) => sum + lesson.progress, 0);
      return Math.round((totalProgress / (lessons.length * 100)) * 100);
    },

    completedLessons: (state) => (courseType) => {
      const userStore = useUserStore();
      const userId = userStore.userId;
      if (!userId || !state.userCourseData[userId] || !state.userCourseData[userId][courseType]) return 0;

      const lessons = state.userCourseData[userId][courseType].lessons || [];
      return lessons.filter(l => l.status === 'completed').length;
    },

    inProgressLessons: (state) => (courseType) => {
      const userStore = useUserStore();
      const userId = userStore.userId;
      if (!userId || !state.userCourseData[userId] || !state.userCourseData[userId][courseType]) return 0;

      const lessons = state.userCourseData[userId][courseType].lessons || [];
      return lessons.filter(l => l.status === 'in-progress').length;
    },

    remainingLessons: (state) => (courseType) => {
      const userStore = useUserStore();
      const userId = userStore.userId;
      if (!userId || !state.userCourseData[userId] || !state.userCourseData[userId][courseType]) return 0;

      const lessons = state.userCourseData[userId][courseType].lessons || [];
      return lessons.filter(l => l.status === 'locked').length;
    },

    completedObjectives: (state) => (courseType) => {
      const userStore = useUserStore();
      const userId = userStore.userId;
      if (!userId || !state.userCourseData[userId] || !state.userCourseData[userId][courseType]) return 0;

      const objectives = state.userCourseData[userId][courseType].learningObjectives || [];
      return objectives.filter(obj => obj.checked).length;
    },
  },

  actions: {
    initializeUserData(courseType) {
      const userStore = useUserStore();
      const userId = userStore.userId;
      if (!userId || !this.courseConfigs[courseType]) return;

      if (!this.userCourseData[userId]) {
        this.userCourseData[userId] = {};
      }

      if (!this.userCourseData[userId][courseType]) {
        const config = this.courseConfigs[courseType];
        this.userCourseData[userId][courseType] = {
          learningObjectives: JSON.parse(JSON.stringify(config.learningObjectives)),
          lessons: JSON.parse(JSON.stringify(config.lessons)),
          notes: [],
          lessonNotes: {},
          achievements: JSON.parse(JSON.stringify(config.achievements)),
          objectivesCollapsed: false,
        };
      }

      if (!this.userCourseData[userId][courseType].lessonNotes) {
        this.userCourseData[userId][courseType].lessonNotes = {};
      }
    },

    updateLessonProgress(courseType, lessonId, progress, status = null) {
      const userStore = useUserStore();
      const userId = userStore.userId;
      if (!userId || !this.userCourseData[userId] || !this.userCourseData[userId][courseType]) return;

      const lesson = this.userCourseData[userId][courseType].lessons.find(l => l.id === lessonId);
      if (lesson) {
        lesson.progress = progress;
        if (status) lesson.status = status;

        if (progress === 100) {
          lesson.status = 'completed';
          this.unlockNextLesson(courseType, lessonId);
          this.updateLearningObjective(courseType, lessonId, true);
        } else if (progress > 0) {
          lesson.status = 'in-progress';
        }

        this.updateAchievements(courseType);
      }
    },

    updateLearningObjective(courseType, lessonId, checked) {
      const userStore = useUserStore();
      const userId = userStore.userId;
      if (!userId || !this.userCourseData[userId] || !this.userCourseData[userId][courseType]) return;

      const objective = this.userCourseData[userId][courseType].learningObjectives.find(obj => obj.lessonId === lessonId);
      if (objective) {
        objective.checked = checked;
      }
    },

    unlockNextLesson(courseType, currentLessonId) {
      const userStore = useUserStore();
      const userId = userStore.userId;
      if (!userId || !this.userCourseData[userId] || !this.userCourseData[userId][courseType]) return;

      const lessons = this.userCourseData[userId][courseType].lessons;
      const currentIndex = lessons.findIndex(l => l.id === currentLessonId);

      if (currentIndex !== -1 && currentIndex < lessons.length - 1) {
        const nextLesson = lessons[currentIndex + 1];
        if (nextLesson.status === 'locked') {
          nextLesson.status = 'unlocked';
        }
      }
    },

    updateAchievements(courseType) {
      const userStore = useUserStore();
      const userId = userStore.userId;
      if (!userId || !this.userCourseData[userId] || !this.userCourseData[userId][courseType]) return;

      const userData = this.userCourseData[userId][courseType];
      const completedCount = userData.lessons.filter(l => l.status === 'completed').length;

      userData.achievements.forEach(ach => {
        switch (ach.name) {
          case 'First Steps':
          case 'Anxiety Helper':
            ach.unlocked = completedCount >= 1;
            break;
          case 'Saver':
          case 'Resilient Mind':
            ach.unlocked = completedCount >= 3;
            break;
          case 'Interest Expert':
          case 'CBT Expert':
            ach.unlocked = completedCount >= 5;
            break;
          case 'Money Maker':
          case 'Emotion Master':
            ach.unlocked = completedCount >= 6;
            break;
          case 'Credit Wise':
          case 'Self-Care Pro':
            ach.unlocked = completedCount >= 8;
            break;
          case 'Financial Master':
          case 'Mental Health Champion':
            ach.unlocked = completedCount >= 10;
            break;
        }
      });
    },

    getNextLesson(courseType) {
      const userStore = useUserStore();
      const userId = userStore.userId;
      if (!userId || !this.userCourseData[userId] || !this.userCourseData[userId][courseType]) return null;

      const lessons = this.userCourseData[userId][courseType].lessons;
      return lessons.find(l => l.status === 'in-progress') || lessons.find(l => l.status === 'unlocked');
    },

    toggleObjectives(courseType) {
      const userStore = useUserStore();
      const userId = userStore.userId;
      if (!userId || !this.userCourseData[userId] || !this.userCourseData[userId][courseType]) return;

      this.userCourseData[userId][courseType].objectivesCollapsed = !this.userCourseData[userId][courseType].objectivesCollapsed;
    },

    addNote(courseType, content) {
      const userStore = useUserStore();
      const userId = userStore.userId;
      if (!userId || !this.userCourseData[userId] || !this.userCourseData[userId][courseType]) return;

      const newNote = {
        id: Date.now(),
        content: content.trim(),
        createdAt: new Date().toISOString(),
      };
      this.userCourseData[userId][courseType].notes.unshift(newNote);
    },

    addLessonNote(courseType, lessonId, content) {
      const userStore = useUserStore();
      const userId = userStore.userId;
      if (!userId || !this.userCourseData[userId] || !this.userCourseData[userId][courseType]) return;

      if (!this.userCourseData[userId][courseType].lessonNotes) {
        this.userCourseData[userId][courseType].lessonNotes = {};
      }

      if (!this.userCourseData[userId][courseType].lessonNotes[lessonId]) {
        this.userCourseData[userId][courseType].lessonNotes[lessonId] = [];
      }

      const newNote = {
        id: Date.now(),
        content: content.trim(),
        createdAt: new Date().toISOString(),
        lessonId: lessonId
      };

      this.userCourseData[userId][courseType].lessonNotes[lessonId].unshift(newNote);
    },

    deleteNote(courseType, noteId) {
      const userStore = useUserStore();
      const userId = userStore.userId;
      if (!userId || !this.userCourseData[userId] || !this.userCourseData[userId][courseType]) return;

      this.userCourseData[userId][courseType].notes = this.userCourseData[userId][courseType].notes.filter(note => note.id !== noteId);
    },

    deleteLessonNote(courseType, lessonId, noteId) {
      const userStore = useUserStore();
      const userId = userStore.userId;
      if (!userId || !this.userCourseData[userId] || !this.userCourseData[userId][courseType]) return;

      if (this.userCourseData[userId][courseType].lessonNotes && this.userCourseData[userId][courseType].lessonNotes[lessonId]) {
        this.userCourseData[userId][courseType].lessonNotes[lessonId] =
          this.userCourseData[userId][courseType].lessonNotes[lessonId].filter(note => note.id !== noteId);
      }
    },

    resetProgress(courseType) {
      const userStore = useUserStore();
      const userId = userStore.userId;
      if (!userId) return;

      if (this.userCourseData[userId] && this.userCourseData[userId][courseType]) {
        delete this.userCourseData[userId][courseType];
      }
      this.initializeUserData(courseType);
    },
  },

  persist: true,
});
