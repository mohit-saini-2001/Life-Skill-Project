initial_modules_data = {
                'financial': {
                    'title': 'Financial Literacy',
                    'description': 'Learn essential financial skills to manage money effectively, understand budgeting, saving, and making smart financial decisions for your future.',
                    'icon': 'ri-money-dollar-circle-line',
                    'iconBg': 'bg-green-100',
                    'iconColor': 'text-green-500',
                    'learningObjectives': [
                        {'id': 1, 'title': 'Understand Financial Risk and Reward',
                         'description': 'Learn the basics of risk and reward in financial decisions and investments.',
                         'checked': False,
                         'lessonId': 1},
                        {'id': 2, 'title': 'Master Savings Goals',
                         'description': 'Develop skills to set realistic savings goals and create strategies to achieve them.',
                         'checked': False, 'lessonId': 2},
                        {'id': 3, 'title': 'Comprehend Compound Interest',
                         'description': 'Understand how compound interest works and its power in long-term financial growth.',
                         'checked': False, 'lessonId': 3},
                        {'id': 4, 'title': 'Grasp Inflation Concepts',
                         'description': 'Learn what inflation is and how it affects your money and purchasing power over time.',
                         'checked': False, 'lessonId': 4},
                        {'id': 5, 'title': 'Build Effective Saving Habits',
                         'description': 'Develop practical strategies and habits for saving money consistently.',
                         'checked': False,
                         'lessonId': 5},
                        {'id': 6, 'title': 'Learn Money-Making Strategies',
                         'description': 'Discover various legitimate ways to earn and make money as a young person.',
                         'checked': False,
                         'lessonId': 6},
                        {'id': 7, 'title': 'Understand Credit Cards',
                         'description': 'Learn the basics of credit cards, their benefits, risks, and responsible usage.',
                         'checked': False, 'lessonId': 7},
                        {'id': 8, 'title': 'Decode Payslips and Income',
                         'description': 'Understand how to read payslips and comprehend various components of income.',
                         'checked': False, 'lessonId': 8},
                        {'id': 9, 'title': 'Master Money Management',
                         'description': 'Develop comprehensive money management skills and financial responsibility.',
                         'checked': False,
                         'lessonId': 9},
                        {'id': 10, 'title': 'Navigate Advanced Credit Concepts',
                         'description': 'Understand advanced credit card concepts and build strong financial literacy foundation.',
                         'checked': False, 'lessonId': 10},
                    ],
                    'lessons': [
                        {'id': 1, 'title': 'Lesson 1: Financial Risk and Reward',
                         'description': 'What is risk and reward? Understanding the basics of financial risk and reward concepts for kids.',
                         'duration': 4, 'progress': 0, 'status': 'unlocked',
                         'videoUrl': 'https://youtu.be/J0GVg3-2rUY?si=kF_wpOwES1A0DqI2',
                         'views': '43K views', 'channel': 'LearningMole',
                         'lesson_questions':{
                             "What does 'risk' mean in financial terms?":[
                                 ('The chance of winning a lottery',False),
                                 ('The possibility of losing money or not achieving a goal',True),
                                 ('The guarantee of profit',False),
                                 ('A form element',False)
                             ],
                             "Which statement about risk and reward is correct?":[
                                 ('High reward always means low risk',False),
                                 ('High reward is often linked with high risk',True),
                                 ('Risk has no effect on reward',False),
                                 ('Low risk always means high reward',False)
                             ],
                             "What is one way to reduce investment risk?": [
                                 ('Put all your money into one investment', False),
                                 ('Diversify investments', True),
                                 ('Ignore market changes', False),
                                 ('Spend instead of investing', False)
                             ],
                             "What is ‘risk tolerance’?": [
                                 ('The amount of money you have to invest', False),
                                 ('Your comfort level with the chance of losing money', True),
                                 ('How much interest you earn', False),
                                 ('The tax you pay on investments', False)
                             ],
                         }},
                        {'id': 2, 'title': 'Lesson 2: Savings Goals',
                         'description': 'What are savings goals? Learn about setting and achieving financial savings goals.',
                         'duration': 3, 'progress': 0, 'status': 'locked',
                         'videoUrl': 'https://youtu.be/v-mlEQ7KW5Q?si=HpGpopC00w7haIFC',
                         'views': '95K views', 'channel': 'LearningMole',
                         'lesson_questions': {
                             "What is a savings goal?": [
                                 ('Money you borrow from a bank', False),
                                 ('A target amount you plan to save', True),
                                 ('A type of bank account', False),
                                 ('An unexpected expense', False)
                             ],
                             "Which of the following is a short-term savings goal?": [
                                 ('Buying a bicycle', True),
                                 ('Saving for retirement', False),
                                 ('Purchasing a house', False),
                                 ('Paying off a 30-year mortgage', False)
                             ],
                             "Why are savings goals important?": [
                                 ('They make spending easier', False),
                                 ('They help you stay focused and motivated', True),
                                 ('They guarantee higher interest rates', False),
                                 ('They replace budgeting', False)
                             ],
                             "What can make a big savings goal easier to achieve?": [
                                 ('Spending money more often', False),
                                 ('Breaking it into smaller steps', True),
                                 ('Ignoring it until you have more money', False),
                                 ('TUsing a credit card', False)
                             ]
                         }
                         },
                        {'id': 3, 'title': 'Lesson 3: Compound Interest',
                         'description': 'What is compound interest? Understanding how compound interest works for kids.',
                         'duration': 5,
                         'progress': 0, 'status': 'locked', 'videoUrl': 'https://youtu.be/d-mKp1qZjek?si=veVJ4KYSkwFhlIJQ',
                         'views': '61K views', 'channel': 'LearningMole',
                         'lesson_questions': {
                             "What does compound interest mean?": [
                                 ('Interest only on the money you deposited', False),
                                 ('Interest earned on both the principal and interest already added', True),
                                 ('A special type of savings account', False),
                                 ('Interest that never changes', False)
                             ],
                             "Which grows faster: compound interest or simple interest?": [
                                 ('Simple interest', False),
                                 ('Compound interest', True),
                                 ('They grow at the same rate', False),
                                 ('Neither grows over time', False)
                             ],
                             "Why is starting to save early important with compound interest?": [
                                 ('It lets you spend more', False),
                                 ('It gives more time for interest to build', True),
                                 ('It avoids paying taxes', False),
                                 ('It stops inflation', False)
                             ],
                             "How can compound interest work against you?": [
                                 ('When you forget to withdraw money', False),
                                 ('When you borrow and interest builds on interest owed', True),
                                 ('When you deposit money into a bank', False),
                                 ('When you receive a paycheck', False)
                             ],
                         }
                        },
                        {'id': 4, 'title': 'Lesson 4: Understanding Inflation',
                         'description': 'What is inflation for kids? Learn about financial education and inflation concepts.',
                         'duration': 6, 'progress': 0, 'status': 'locked',
                         'videoUrl': 'https://youtu.be/3I81-P_lwvw?si=zwVAVHqsd6abtxIh',
                         'views': '56K views', 'channel': 'LearningMole',
                         'lesson_questions': {
                             "What is inflation?": [
                                 ('Prices staying the same', False),
                                 ('Prices increasing over time', True),
                                 ('The value of money increasing', False),
                                 ('A drop in cost of living', False)
                             ],
                             "When inflation happens, what occurs?": [
                                 ('Money buys more', False),
                                 ('Money buys less', True),
                                 ('Value stays same', False),
                                 ('The economy stops', False)
                             ],
                             "Why can high inflation be harmful?": [
                                 ('Goods become free', False),
                                 ('People can afford less', True),
                                 ('Savings value increases', False),
                                 ('It only affects rich people', False)
                             ],
                             "If inflation is higher than your interest rate, what happens to your money?": [
                                 ('Increases faster', False),
                                 ('Stays same', False),
                                 ('Loses value', True),
                                 ('Doubles in value', False)
                             ],
                         }
                         },
                        {'id': 5, 'title': 'Lesson 5: How to Save Money',
                         'description': 'Financial literacy for kids - practical tips on how to help kids save money effectively.',
                         'duration': 5, 'progress': 0, 'status': 'locked',
                         'videoUrl': 'https://youtu.be/QQgOJoZduRc?si=ZPel8aooE7H9yjmy',
                         'views': '162K views', 'channel': 'LearningMole',
                         'lesson_questions':{
                                "What does saving money mean?": [
                                    ('Spending all income', False),
                                    ('Setting money aside', True),
                                    ('Borrowing from a bank', False),
                                    ('Using credit cards', False)
                                ],
                                "Why start saving young?": [
                                    ('Earn more interest early', True),
                                    ('Avoid taxes', False),
                                    ('Spend more now', False),
                                    ('Bank requires it', False)
                                ],
                                "One way to motivate kids to save?": [
                                    ('Set clear goal', True),
                                    ('Spend freely', False),
                                    ('Hide money', False),
                                    ('Use credit cards', False)
                                ],
                                "Why keep savings safe?": [
                                    ('Earn travel miles', False),
                                    ('Prevent spending', True),
                                    ('Make it harder to access', False),
                                    ('Coins are dangerous', False)
                                ]
                            }
                         },
                        {'id': 6, 'title': 'Lesson 6: Making Money Tips',
                         'description': 'How to make money tips - financial education covering various ways kids can earn money.',
                         'duration': 3, 'progress': 0, 'status': 'locked',
                         'videoUrl': 'https://youtu.be/XHwcbRjWEds?si=wiidTepk6dWm1Z_e',
                         'views': '403K views', 'channel': 'LearningMole',
                         'lesson_questions':{
                                "What is a budget?": [
                                    ('Bank account', False),
                                    ('Plan for money', True),
                                    ('List of expensive items', False),
                                    ('For businesses only', False)
                                ],
                                "Why is a budget important?": [
                                    ('Spend more', False),
                                    ('Avoid overspending', True),
                                    ('Increase inflation', False),
                                    ('Stop saving', False)
                                ],
                                "What is included in a budget?": [
                                    ('Only expenses', False),
                                    ('Income, expenses, savings', True),
                                    ('Only savings', False),
                                    ('Just fun money', False)
                                ],
                                "If income changes, you should?": [
                                    ('Keep same budget', False),
                                    ('Adjust budget', True),
                                    ('Stop budgeting', False),
                                    ('Spend freely', False)
                                ]
                            }
                         },
                        {'id': 7, 'title': 'Lesson 7: Understanding Credit Cards',
                         'description': 'What is a credit card? Financial literacy for kids explaining credit card basics.',
                         'duration': 3, 'progress': 0, 'status': 'locked',
                         'videoUrl': 'https://youtu.be/Z0cbjc54kjI?si=cPVrtNOYQghWFPIm',
                         'views': '89K views', 'channel': 'LearningMole',
                         'lesson_questions':{
                                "First step in setting a budget?": [
                                    ('Decide what to buy', False),
                                    ('Know your income', True),
                                    ('Spend all money first', False),
                                    ('Guess expenses', False)
                                ],
                                "Which is a need?": [
                                    ('Video game', False),
                                    ('School supplies', True),
                                    ('Candy', False),
                                    ('Movie tickets', False)
                                ],
                                "In 50-30-20, the '20' means?": [
                                    ('Fun money', False),
                                    ('Taxes', False),
                                    ('Savings', True),
                                    ('Bills', False)
                                ],
                                "Why review budget?": [
                                    ('Make harder', False),
                                    ('Adjust for changes', True),
                                    ('Spend more', False),
                                    ('Avoid tracking', False)
                                ]
                            }
                         },
                        {'id': 8, 'title': 'Lesson 8: What is a Payslip?',
                         'description': 'Financial literacy for kids - understanding payslips and financial education basics.',
                         'duration': 3, 'progress': 0, 'status': 'locked',
                         'videoUrl': 'https://youtu.be/a5Qu1YN43P8?si=rgM05b6KE26oWlW6',
                         'views': '11K views', 'channel': 'LearningMole',
                         'lesson_questions': {
                                "What is opportunity cost?": [
                                    ('Price tag', False),
                                    ('Value of next best option given up', True),
                                    ('Store discount', False),
                                    ('Total paid', False)
                                ],
                                "Example of opportunity cost?": [
                                    ('Buy ice cream instead of saving for book', True),
                                    ('Save money', False),
                                    ('Count coins', False),
                                    ('Watch TV', False)
                                ],
                                "Why think about opportunity cost?": [
                                    ('Guarantee money', False),
                                    ('Better decisions', True),
                                    ('Remove risks', False),
                                    ('Make choices harder', False)
                                ],
                                "What can it include besides money?": [
                                    ('Only food', False),
                                    ('Time or missed chances', True),
                                    ('Just items', False),
                                    ('Only store buys', False)
                                ]
                            }
                         },
                        {'id': 9, 'title': 'Lesson 9: Teaching Kids About Money',
                         'description': 'Comprehensive financial literacy for kids covering finance basics and money management.',
                         'duration': 4, 'progress': 0, 'status': 'locked',
                         'videoUrl': 'https://youtu.be/VxmTTvGezro?si=J89jHjovy5R504Ng',
                         'views': '140K views', 'channel': 'LearningMole',
                         'lesson_questions':{
                                "Which is a need?": [
                                    ('Designer sneakers', False),
                                    ('Smartphone', False),
                                    ('Clean water', True),
                                    ('Movie tickets', False)
                                ],
                                "What is a want?": [
                                    ('Necessary for survival', False),
                                    ('Nice but non-essential', True),
                                    ('Costs a lot', False),
                                    ('Already owned', False)
                                ],
                                "Why know needs vs wants?": [
                                    ('Easier budgeting', True),
                                    ('Spend more on wants', False),
                                    ('Buy expensive items', False),
                                    ('Stop saving', False)
                                ],
                                "Which comes first in spending?": [
                                    ('Wants', False),
                                    ('Needs', True),
                                    ('Entertainment', False),
                                    ('Luxury goods', False)
                                ]
                            }
                         },
                        {'id': 10, 'title': 'Lesson 10: Advanced Credit Card Concepts',
                         'description': 'Advanced financial education for kids about credit cards and financial literacy.',
                         'duration': 4, 'progress': 0, 'status': 'locked',
                         'videoUrl': 'https://youtu.be/j2ldtNxzE38?si=gu0W2c9pze5bgOJi',
                         'views': '34K views', 'channel': 'LearningMole',
                         'lesson_questions':{
                                "Main purpose of money?": [
                                    ('Make life harder', False),
                                    ('Medium of exchange', True),
                                    ('Increase inflation', False),
                                    ('Replace savings', False)
                                ],
                                "Which is NOT money?": [
                                    ('Coins', False),
                                    ('Paper bills', False),
                                    ('Trading apples for bananas', True),
                                    ('Digital balance', False)
                                ],
                                "Money as store of value means?": [
                                    ('Keep for later', True),
                                    ('Use right away', False),
                                    ('Grows on trees', False),
                                    ('Disappears', False)
                                ],
                                "Why does money have value?": [
                                    ('Made of gold', False),
                                    ('People trust it', True),
                                    ('Colorful', False),
                                    ('Free to print', False)
                                ]
                            }
                         },
                    ],
                    'achievements': [
                        {'name': 'First Steps', 'icon': 'ri-trophy-line', 'unlocked': False},
                        {'name': 'Saver', 'icon': 'ri-funds-line', 'unlocked': False},
                        {'name': 'Interest Expert', 'icon': 'ri-line-chart-line', 'unlocked': False},
                        {'name': 'Money Maker', 'icon': 'ri-shopping-cart-line', 'unlocked': False},
                        {'name': 'Credit Wise', 'icon': 'ri-bank-line', 'unlocked': False},
                        {'name': 'Financial Master', 'icon': 'ri-calendar-check-line', 'unlocked': False},
                    ]
                },
                'communication': {
                    'title': 'Social Emotional Learning',
                    'description': 'Develop essential social and emotional skills for better mental health, communication, and personal relationships.',
                    'icon': 'ri-heart-3-line',
                    'iconBg': 'bg-pink-100',
                    'iconColor': 'text-pink-500',
                    'learningObjectives': [
                        {'id': 1, 'title': 'Master Social Anxiety Management',
                         'description': 'Learn tips and coping skills to manage social anxiety effectively using courage ladder techniques.',
                         'checked': False, 'lessonId': 1},
                        {'id': 2, 'title': 'Build Resilience Skills',
                         'description': 'Develop 12 resilience building coping skills to handle challenges and setbacks.',
                         'checked': False, 'lessonId': 2},
                        {'id': 3, 'title': 'Practice Anxiety Relief Techniques',
                         'description': 'Master 10 anxiety coping skills and 5-minute techniques to calm down effectively.',
                         'checked': False, 'lessonId': 3},
                        {'id': 4, 'title': 'Understand CBT Thought Patterns',
                         'description': 'Learn cognitive behavioral therapy thought-choosing techniques for better mental health.',
                         'checked': False, 'lessonId': 4},
                        {'id': 5, 'title': 'Recognize Cognitive Distortions',
                         'description': 'Identify and overcome automatic negative thoughts (ANTs) and thinking traps.',
                         'checked': False, 'lessonId': 5},
                        {'id': 6, 'title': 'Apply CBT Triangle Concepts',
                         'description': 'Understand the relationship between thoughts, feelings, and actions in CBT.',
                         'checked': False,
                         'lessonId': 6},
                        {'id': 7, 'title': 'Master CBT Tools',
                         'description': 'Learn and apply Catch, Check, Change CBT tools for better emotional regulation.',
                         'checked': False, 'lessonId': 7},
                        {'id': 8, 'title': 'Cope with Grief and Loss',
                         'description': 'Develop healthy coping skills for grief, loss, and bereavement situations.',
                         'checked': False,
                         'lessonId': 8},
                        {'id': 9, 'title': 'Manage Test Anxiety',
                         'description': 'Learn effective strategies, tips, and affirmations for managing test anxiety.',
                         'checked': False, 'lessonId': 9},
                        {'id': 10, 'title': 'Practice Self-Care',
                         'description': 'Understand how to take care of your body, mind, and feelings through self-care practices.',
                         'checked': False, 'lessonId': 10},
                    ],
                    'lessons': [
                        {'id': 1, 'title': 'Social Anxiety for Kids and Teens',
                         'description': 'Tips and Coping Skills | Courage Ladder',
                         'duration': 5, 'progress': 0, 'status': 'unlocked',
                         'videoUrl': 'https://www.youtube.com/watch?v=BmX6GXDvlLM&list=PLri5-TQXBuZ0e-NKfvQpSiWYIg9ehx2v3&index=1',
                         'views': '1.3K views', 'channel': 'Mental Health Center Kids',
                         'lesson_questions':{
                            "What is the main idea behind the 'Courage Ladder' for social anxiety?": [
                                ("Avoiding all social situations", False),
                                ("Gradually facing fears step-by-step", True),
                                ("Ignoring anxious thoughts", False),
                                ("Asking others to speak for you", False)
                            ],
                            "Which of the following is a physical symptom of social anxiety?": [
                                ("Sweating and rapid heartbeat", True),
                                ("Improved memory", False),
                                ("Feeling hungry", False),
                                ("Falling asleep easily", False)
                            ],
                            "Which coping strategy is recommended for social anxiety?": [
                                ("Positive self-talk", True),
                                ("Skipping events", False),
                                ("Avoiding friends", False),
                                ("Overthinking", False)
                            ]
                        }},
                        {'id': 2, 'title': 'Resilience for Kids',
                         'description': 'How to Build Resilience in Students | 12 Resilience Building Coping Skills',
                         'duration': 5,
                         'progress': 0, 'status': 'locked',
                         'videoUrl': 'https://www.youtube.com/watch?v=EwgbUS87DTI&list=PLri5-TQXBuZ0e-NKfvQpSiWYIg9ehx2v3&index=2',
                         'views': '5.4K views', 'channel': 'Mental Health Center Kids',
                         'lesson_questions': {
                                "What does resilience mean?": [
                                    ("Avoiding challenges", False),
                                    ("Bouncing back after setbacks", True),
                                    ("Never feeling sad", False),
                                    ("Winning every competition", False)
                                ],
                                "Which is a key factor in building resilience?": [
                                    ("Supportive relationships", True),
                                    ("Ignoring emotions", False),
                                    ("Avoiding change", False),
                                    ("Blaming others", False)
                                ],
                                "Why is resilience important for students?": [
                                    ("It helps them face challenges positively", True),
                                    ("It ensures they never fail", False),
                                    ("It makes them avoid risks", False),
                                    ("It removes all stress", False)
                                ]
                            }},
                        {'id': 3, 'title': 'Anxiety Relief Exercises',
                         'description': '10 Anxiety Coping Skills for Kids | 5-minute Techniques to Calm Down',
                         'duration': 5,
                         'progress': 0, 'status': 'locked',
                         'videoUrl': 'https://www.youtube.com/watch?v=uiKtq1Q3Cwg&list=PLri5-TQXBuZ0e-NKfvQpSiWYIg9ehx2v3&index=4',
                         'views': '9.1K views', 'channel': 'Mental Health Center Kids',
                         'lesson_questions':{
                            "Which of these is a quick anxiety relief technique?": [
                                ("Deep breathing", True),
                                ("Skipping meals", False),
                                ("Avoiding friends", False),
                                ("Watching scary movies", False)
                            ],
                            "How long can these calming exercises take?": [
                                ("Less than 5 minutes", True),
                                ("Over 2 hours", False),
                                ("1 full day", False),
                                ("A week", False)
                            ],
                            "Which coping skill helps distract from anxiety?": [
                                ("Drawing or coloring", True),
                                ("Overthinking", False),
                                ("Procrastinating", False),
                                ("Staying in bed all day", False)
                            ]
                        }},
                        {'id': 4, 'title': 'CBT Thought-Choosing Journey',
                         'description': 'Social Emotional Learning for Kids | FREE Companion Workbook!', 'duration': 3,
                         'progress': 0,
                         'status': 'locked',
                         'videoUrl': 'https://www.youtube.com/watch?v=2GWw6MSqCCY&list=PLri5-TQXBuZ0e-NKfvQpSiWYIg9ehx2v3&index=4',
                         'views': '4.2K views', 'channel': 'Mental Health Center Kids',
                         'lesson_questions':{
                                "What does CBT stand for?": [
                                    ("Cognitive Behavioral Therapy", True),
                                    ("Creative Brain Training", False),
                                    ("Child Behavior Tracking", False),
                                    ("Cognitive Balance Tips", False)
                                ],
                                "What is the main goal of CBT?": [
                                    ("To change unhelpful thoughts and behaviors", True),
                                    ("To avoid emotions", False),
                                    ("To memorize facts", False),
                                    ("To play more games", False)
                                ],
                                "In the 'thought-choosing journey', what should kids aim for?": [
                                    ("Choosing balanced, helpful thoughts", True),
                                    ("Thinking only about the past", False),
                                    ("Ignoring all feelings", False),
                                    ("Expecting the worst", False)
                                ]
                            }},
                        {'id': 5, 'title': 'Cognitive Distortions for Kids',
                         'description': 'Automatic Negative Thoughts (ANTs) | Thinking Traps - CBT for Kids', 'duration': 5,
                         'progress': 0, 'status': 'locked',
                         'videoUrl': 'https://www.youtube.com/watch?v=s1F7LWfVnAM&list=PLri5-TQXBuZ0e-NKfvQpSiWYIg9ehx2v3&index=5',
                         'views': '17K views', 'channel': 'Mental Health Center Kids',
                         'lesson_questions':{
                                "What are ANTs in CBT?": [
                                    ("Automatic Negative Thoughts", True),
                                    ("Animal Nature Traits", False),
                                    ("Amazing New Tools", False),
                                    ("Active Neuro Therapy", False)
                                ],
                                "Which is an example of a cognitive distortion?": [
                                    ("Mind reading", True),
                                    ("Deep breathing", False),
                                    ("Playing sports", False),
                                    ("Eating healthy", False)
                                ],
                                "How can kids challenge ANTs?": [
                                    ("Catch, Check, Change method", True),
                                    ("Avoid all thoughts", False),
                                    ("Keep believing them", False),
                                    ("Ignore positive events", False)
                                ]
                            }},
                        {'id': 6, 'title': 'The Cognitive (CBT) Triangle',
                         'description': 'Cognitive Behavioral Therapy for Kids | Thoughts, Feelings, Actions',
                         'duration': 4,
                         'progress': 0, 'status': 'locked',
                         'videoUrl': 'https://www.youtube.com/watch?v=5sS89MbOjjw&list=PLri5-TQXBuZ0e-NKfvQpSiWYIg9ehx2v3&index=6',
                         'views': '37K views', 'channel': 'Mental Health Center Kids',
                         'lesson_questions':{
                            "What three parts make up the CBT triangle?": [
                                ("Thoughts, Feelings, Actions", True),
                                ("Mind, Body, Spirit", False),
                                ("Sleep, Food, Exercise", False),
                                ("Past, Present, Future", False)
                            ],
                            "How are these parts connected?": [
                                ("Each one influences the others", True),
                                ("They are unrelated", False),
                                ("Only thoughts matter", False),
                                ("Only actions matter", False)
                            ],
                            "Changing your actions can affect your:": [
                                ("Feelings and thoughts", True),
                                ("Shoe size", False),
                                ("Favorite color", False),
                                ("Age", False)
                            ]
                        }},
                        {'id': 7, 'title': 'Cognitive Behavioral Therapy For Kids',
                         'description': 'What Is CBT? | CBT Tools - Catch, Check, Change', 'duration': 5, 'progress': 0,
                         'status': 'locked',
                         'videoUrl': 'https://www.youtube.com/watch?v=SiH6UnoujNc&list=PLri5-TQXBuZ0e-NKfvQpSiWYIg9ehx2v3&index=7',
                         'views': '16K views', 'channel': 'Mental Health Center Kids',
                         'lesson_questions':{
                            "What does the 'Catch' step involve?": [
                                ("Noticing an unhelpful thought", True),
                                ("Running after someone", False),
                                ("Avoiding emotions", False),
                                ("Ignoring feelings", False)
                            ],
                            "What does 'Check' mean in CBT?": [
                                ("Ask if the thought is true and helpful", True),
                                ("Write a check for money", False),
                                ("Skip thinking", False),
                                ("Keep believing the thought", False)
                            ],
                            "What happens in the 'Change' step?": [
                                ("Replace unhelpful thoughts with balanced ones", True),
                                ("Ignore all thoughts", False),
                                ("Tell someone else to think for you", False),
                                ("Avoid challenges", False)
                            ]
                        }},
                        {'id': 8, 'title': 'Ways To Cope With Grief for Kids',
                         'description': 'Coping Skills for Grief and Loss | Bereavement for Kids and Teens', 'duration': 5,
                         'progress': 0,
                         'status': 'locked',
                         'videoUrl': 'https://www.youtube.com/watch?v=F5lN1ZXU_Q0&list=PLri5-TQXBuZ0e-NKfvQpSiWYIg9ehx2v3&index=8',
                         'views': '6.2K views', 'channel': 'Mental Health Center Kids',
                         'lesson_questions':{
                                "Which of these is a healthy way to cope with grief?": [
                                    ("Talking to someone you trust", True),
                                    ("Keeping all feelings inside", False),
                                    ("Pretending nothing happened", False),
                                    ("Avoiding friends", False)
                                ],
                                "Grief is:": [
                                    ("A natural response to loss", True),
                                    ("A type of food", False),
                                    ("A game", False),
                                    ("A new hobby", False)
                                ],
                                "Which activity can help during grief?": [
                                    ("Drawing or writing about your feelings", True),
                                    ("Ignoring memories", False),
                                    ("Isolating from others", False),
                                    ("Hiding emotions", False)
                                ]
                            }},
                        {'id': 9, 'title': 'Test Anxiety Strategies For Kids',
                         'description': 'Tips-Coping Skills-Affirmations-Elementary-Middle School Students', 'duration': 5,
                         'progress': 0,
                         'status': 'locked',
                         'videoUrl': 'https://www.youtube.com/watch?v=E44XnVP7g18&list=PLri5-TQXBuZ0e-NKfvQpSiWYIg9ehx2v3&index=9',
                         'views': '38K views', 'channel': 'Mental Health Center Kids',
                         'lesson_questions':{
                                "What is a common symptom of test anxiety?": [
                                    ("Nervousness and sweaty palms", True),
                                    ("Better concentration", False),
                                    ("Feeling sleepy", False),
                                    ("Increased appetite", False)
                                ],
                                "Which strategy helps reduce test anxiety?": [
                                    ("Deep breathing before the test", True),
                                    ("Avoiding all study", False),
                                    ("Thinking negative thoughts", False),
                                    ("Arriving late", False)
                                ],
                                "Why are positive affirmations useful?": [
                                    ("They boost confidence", True),
                                    ("They make the test easier", False),
                                    ("They give you the answers", False),
                                    ("They replace studying", False)
                                ]
                            }},
                        {'id': 10, 'title': 'Self-Care For Kids',
                         'description': 'A Guide to Taking Care of Your Body, Mind, and Feelings | Self Care Tips',
                         'duration': 5,
                         'progress': 0, 'status': 'locked',
                         'videoUrl': 'https://www.youtube.com/watch?v=6t_Elb_OcQY&list=PLri5-TQXBuZ0e-NKfvQpSiWYIg9ehx2v3&index=10',
                         'views': '50K views', 'channel': 'Mental Health Center Kids',
                         'lesson_questions':{
                            "Which of these is part of self-care?": [
                                ("Eating nutritious foods", True),
                                ("Skipping meals", False),
                                ("Playing video games all night", False),
                                ("Ignoring feelings", False)
                            ],
                            "Self-care helps:": [
                                ("Maintain overall health and well-being", True),
                                ("Avoid all responsibilities", False),
                                ("Never feel sad again", False),
                                ("Eliminate all problems", False)
                            ],
                            "Which activity is good for mental self-care?": [
                                ("Practicing mindfulness", True),
                                ("Overthinking", False),
                                ("Avoiding friends", False),
                                ("Comparing yourself to others", False)
                            ]
                        }},
                    ],
                    'achievements': [
                        {'name': 'Anxiety Helper', 'icon': 'ri-heart-line', 'unlocked': False},
                        {'name': 'Resilient Mind', 'icon': 'ri-shield-line', 'unlocked': False},
                        {'name': 'CBT Expert', 'icon': 'ri-brain-line', 'unlocked': False},
                        {'name': 'Emotion Master', 'icon': 'ri-emotion-line', 'unlocked': False},
                        {'name': 'Self-Care Pro', 'icon': 'ri-leaf-line', 'unlocked': False},
                        {'name': 'Mental Health Champion', 'icon': 'ri-medal-line', 'unlocked': False},
                    ]
                }
            }