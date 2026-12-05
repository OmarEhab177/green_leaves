from django.shortcuts import render

FOUNDATION_POINTS = [
    {"title": "Small class sizes for personalized attention", "icon": "users"},
    {"title": "Qualified, experienced, and caring teachers", "icon": "academic"},
    {"title": "International and Arabic curriculum integration", "icon": "book"},
    {"title": "Focus on values, morals, and social skills", "icon": "heart"},
    {"title": "Safe, hygienic, and child-friendly facilities", "icon": "shield"},
]

PROGRAMS = [
    {
        "name": "Nursery",
        "ages": "1.10 – 2.9 years",
        "blurb": "We provide a warm and nurturing atmosphere with home-like amenities to allow your child to feel loved and secure.",
        "bg": "bg-[#eefaf9]",
        "bar": "bg-teal",
        "accent": "text-teal",
        "image": "figma/images/image-010.jpg",
        "points": [
            "Warm, home-like environment for security",
            "Individual schedules to match home routines",
            "Sensory play and exploration activities",
            "Introduction to social interaction",
            "Motor skills development through play",
            "Your Baby Can Read early literacy exposure",
            "Daily communication with parents",
        ],
    },
    {
        "name": "KG 1",
        "ages": "2.10 – 3.9 years",
        "blurb": "A program designed to provide a strong foundation for children, preparing them for preschool and beyond.",
        "bg": "bg-[#fff4ea]",
        "bar": "bg-orange",
        "accent": "text-orange",
        "image": "figma/images/image-012.png",
        "points": [
            "Jolly Phonics for joyful letter sound learning",
            "\"I Can Do Math\" Level 1 Introduction",
            "Self-help skills development",
            "Social skills and sharing with peers",
            "Daily Arabic and Quran lessons",
            "Creative art and music activities",
            "Language skills enhancement programs",
        ],
    },
    {
        "name": "KG 2",
        "ages": "3.10 – 4.9 years",
        "blurb": "Building on the KG 1 foundation, children engage in more structured learning while maintaining play-based approaches.",
        "bg": "bg-[#f4faea]",
        "bar": "bg-lime",
        "accent": "text-lime",
        "image": "figma/images/image-016.png",
        "points": [
            "Advanced phonics and reading preparation",
            "Mathematical concepts through play",
            "Science exploration activities",
            "Dramatic play and role-playing",
            "Enhanced Arabic language development",
            "Physical education and outdoor play",
            "Social-emotional skills development",
        ],
    },
    {
        "name": "KG 3",
        "ages": "4.10 – 5.9 years",
        "blurb": "Our advanced program prepares children for a seamless transition to primary school.",
        "bg": "bg-[#fffbeb]",
        "bar": "bg-[#f0c419]",
        "accent": "text-[#c99a00]",
        "image": "figma/images/image-004.jpg",
        "points": [
            "Comprehensive literacy and writing skills",
            "Advanced mathematics concepts",
            "Primary school readiness preparation",
            "Independent learning skills",
            "Project-based learning experiences",
            "Leadership and presentation skills",
            "Complete Arabic and Islamic studies",
        ],
    },
]

APPROACH_ITEMS = [
    {"title": "Play-Based Learning", "text": "Hands-on activities that make learning fun and engaging."},
    {"title": "Jolly Phonics", "text": "Joyful approach to teaching letter sounds and reading."},
    {"title": "Your Baby Can Read", "text": "Early literacy program starting from infancy."},
    {"title": "I Can Do Math", "text": "Building strong numeracy foundations through play."},
    {"title": "Arabic & Quran", "text": "Daily Arabic language and Quran lessons integrated."},
    {"title": "Social Development", "text": "Focus on manners, values, and interpersonal skills."},
]

LEARNING_AREAS = [
    {"title": "Language & Literacy", "text": "Reading, writing, and communication", "color": "bg-[#eefaf9]", "icon": "book"},
    {"title": "Mathematics", "text": "Numbers, patterns, and problem-solving", "color": "bg-[#fff4ea]", "icon": "calculator"},
    {"title": "Creative Arts", "text": "Drawing, painting, crafts, and expression", "color": "bg-[#ffe8ec]", "icon": "palette"},
    {"title": "Music & Movement", "text": "Singing, dancing, and rhythm activities", "color": "bg-[#f3eaff]", "icon": "music"},
    {"title": "Arabic & Quran", "text": "Daily Arabic lessons and Quran memorization", "color": "bg-[#fffbeb]", "icon": "star"},
    {"title": "Social & Emotional", "text": "Manners, values, and interpersonal skills", "color": "bg-[#ffe8ec]", "icon": "heart"},
    {"title": "Physical Development", "text": "Gross and fine motor skills activities", "color": "bg-[#e8f0ff]", "icon": "sun"},
    {"title": "Science & Nature", "text": "Exploration, discovery, and experiments", "color": "bg-[#f4faea]", "icon": "leaf"},
]

DAILY_SCHEDULE = [
    {"time": "8:00 AM", "title": "Arrival & Free Play", "text": "Children arrive, settle in, and engage in chosen activities"},
    {"time": "8:30 AM", "title": "Morning Assembly & Quran", "text": "Group gathering, Du'aa, and Quran recitation"},
    {"time": "9:00 AM", "title": "Circle Time & Phonics", "text": "Jolly Phonics, songs, and group discussions"},
    {"time": "9:45 AM", "title": "Learning Centers", "text": "Rotating through literacy, math, and science stations"},
    {"time": "10:30 AM", "title": "Snack Break", "text": "Healthy snacks and social time"},
    {"time": "11:00 AM", "title": "Outdoor Play", "text": "Physical activities and gross motor development"},
    {"time": "11:45 AM", "title": "Creative Activities", "text": "Art, music, drama, and crafts"},
    {"time": "12:30 PM", "title": "Lunch Time", "text": "Nutritious meal and social interaction"},
    {"time": "1:00 PM", "title": "Story Time & Dismissal", "text": "Reading session and preparation for home"},
    {"time": "1:30 PM", "title": "Dismissal", "text": "Parents pick up children"},
]

CORE_VALUES = [
    {"title": "Love & Care", "text": "Every child is treated with unconditional love and respect.", "color": "bg-[#ffe8ec]", "icon": "heart"},
    {"title": "Educational Excellence", "text": "We pursue the highest standards in curriculum and teaching.", "color": "bg-[#eefaf9]", "icon": "book"},
    {"title": "Safety First", "text": "A secure, hygienic environment where children can explore freely.", "color": "bg-[#e8f0ff]", "icon": "shield"},
    {"title": "Community", "text": "Building strong partnerships with parents and families.", "color": "bg-[#f3eaff]", "icon": "users"},
    {"title": "Integrity", "text": "Operating with transparency, honesty, and ethical principles.", "color": "bg-[#fffbeb]", "icon": "award"},
    {"title": "Innovation", "text": "Continuously improving learning methods for the best outcomes.", "color": "bg-[#f4faea]", "icon": "star"},
]

ADMISSION_STEPS = [
    {
        "step": "1",
        "title": "Submit Application",
        "text": "Complete the online application form with your child and family info.",
        "color": "bg-teal",
        "icon": "clipboard",
    },
    {
        "step": "2",
        "title": "Schedule Assessment",
        "text": "We will contact you to schedule a friendly assessment and school tour.",
        "color": "bg-orange",
        "icon": "calendar",
    },
    {
        "step": "3",
        "title": "Submit Documents",
        "text": "Provide required documents including ID, birth certificate, and medical report.",
        "color": "bg-lime",
        "icon": "document",
    },
    {
        "step": "4",
        "title": "Complete Payment",
        "text": "Pay the reservation fee to secure your child's place for the academic year.",
        "color": "bg-[#f0c419]",
        "icon": "credit-card",
    },
]

REQUIRED_DOCUMENTS = [
    "Saudi Citizenship Card or Valid Iqama Copy",
    "Copy of Child's Birth Certificate",
    "Official Medical Report with up-to-date immunizations",
    "Eight Recent Passport Size Photos of your Child",
    "Doctor's Report",
]

FEE_ROWS = [
    {
        "program": "Nursery + KG 1",
        "ages": "1.10 – 3.9",
        "reservation": "4,500",
        "first": "8,000",
        "second": "7,000",
        "third": "4,000",
        "total": "23,500",
    },
    {
        "program": "KG 2 + KG 3",
        "ages": "3.10 – 5.9",
        "reservation": "4,500",
        "first": "8,000",
        "second": "7,000",
        "third": "4,500",
        "total": "24,000",
    },
]

FEE_EXTRAS = [
    {"title": "New Student Registration", "amount": "SR 1,200"},
    {"title": "Two-Way Transport", "amount": "SR 5,826"},
    {"title": "One-Way Transport", "amount": "SR 2,913"},
]

POLICIES = [
    {
        "title": "Registration & Reservation Fees",
        "text": "Registration and reservation fees secure your child's seat and are outlined in the fee structure above.",
    },
    {
        "title": "Payment Schedule",
        "text": "Tuition is collected in installments across the academic year according to the published schedule.",
    },
    {
        "title": "Discounts Available",
        "text": "Sibling and other applicable discounts may be available. Please contact the office for current offers.",
    },
    {
        "title": "Uniform & Books",
        "text": "School uniform and learning materials details are provided upon acceptance.",
    },
    {
        "title": "Transportation",
        "text": "Optional one-way and two-way transport services are available subject to route coverage.",
    },
    {
        "title": "Withdrawal Policy",
        "text": "Withdrawal terms and fee adjustments follow school policy and Ministry guidelines.",
    },
]


def home(request):
    return render(
        request,
        "pages/home.html",
        {
            "foundation_points": FOUNDATION_POINTS,
            "programs": PROGRAMS,
            "approach_items": APPROACH_ITEMS,
        },
    )


def about(request):
    return render(
        request,
        "pages/about.html",
        {
            "core_values": CORE_VALUES,
        },
    )


def programs(request):
    return render(
        request,
        "pages/programs.html",
        {
            "programs": PROGRAMS,
            "learning_areas": LEARNING_AREAS,
            "daily_schedule": DAILY_SCHEDULE,
        },
    )


def admissions(request):
    return render(
        request,
        "pages/admissions.html",
        {
            "admission_steps": ADMISSION_STEPS,
            "required_documents": REQUIRED_DOCUMENTS,
            "fee_rows": FEE_ROWS,
            "fee_extras": FEE_EXTRAS,
            "policies": POLICIES,
        },
    )


def contact(request):
    return render(request, "pages/contact.html")

