from flask import Blueprint
from flask_restful import Api
from backend.admin_pages.resources import AdminLogin, AdminLogout

admin_auth_bp = Blueprint('admin_auth', __name__)
admin_auth_api = Api(admin_auth_bp)

admin_auth_api.add_resource(AdminLogin, '/login')
admin_auth_api.add_resource(AdminLogout, '/logout')

lesson_questions = {
    "Social Anxiety for Kids and Teens | Tips and Coping Skills | Courage Ladder": {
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
    },

    "Resilience for Kids | How to Build Resilience in Students | 12 Resilience Building Coping Skills": {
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
    },

    "Anxiety Relief Exercises | 10 Anxiety Coping Skills for Kids | 5-minute Techniques to Calm Down": {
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
    },

    "Your CBT Thought-Choosing Journey | Social Emotional Learning for Kids": {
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
    },

    "Cognitive Distortions for Kids - Automatic Negative Thoughts (ANTs) | Thinking Traps - CBT for Kids": {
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
    },

    "The Cognitive (CBT) Triangle | Cognitive Behavioral Therapy for Kids | Thoughts, Feelings, Actions": {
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
    },

    "Cognitive Behavioral Therapy For Kids | What Is CBT? | CBT Tools - Catch, Check, Change": {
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
    },

    "Ways To Cope With Grief for Kids | Coping Skills for Grief and Loss | Bereavement for Kids and Teens": {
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
    },

    "Test Anxiety Strategies For Kids | Tips-Coping Skills-Affirmations-Elementary-Middle School Students": {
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
    },

    "Self-Care For Kids: A Guide to Taking Care of Your Body, Mind, and Feelings | Self Care Tips": {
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
    }
}

