from django.shortcuts import render

FOUNDATION_POINTS = [
    "Small class sizes for personalized attention",
    "Qualified, experienced, and caring teachers",
    "Safe, stimulating, and well-equipped campus",
    "Strong early literacy and numeracy foundations",
    "Arabic, Quran, and character education every day",
]

PROGRAMS = [
    {
        "name": "Nursery",
        "ages": "1.10 – 2.9 years",
        "blurb": "Gentle first steps into school life through play, routines, and sensory discovery.",
        "bg": "bg-[#eefaf9]",
        "bar": "bg-teal",
        "accent": "text-teal",
        "image": "figma/images/image-010.jpg",
        "points": [
            "Daily communication with parents",
            "Sensory play and exploration",
            "Social skills development",
            "Safe, nurturing routines",
        ],
    },
    {
        "name": "KG 1",
        "ages": "2.10 – 3.9 years",
        "blurb": "Building language, motor skills, and social confidence in a joyful setting.",
        "bg": "bg-[#fff4ea]",
        "bar": "bg-orange",
        "accent": "text-orange",
        "image": "figma/images/image-012.png",
        "points": [
            "Jolly Phonics foundations",
            "Daily Arabic and Quran lessons",
            "Creative art and music activities",
            "Growing independence and confidence",
        ],
    },
    {
        "name": "KG 2",
        "ages": "3.10 – 4.9 years",
        "blurb": "Growing independence with phonics, early math, and creative exploration.",
        "bg": "bg-[#f4faea]",
        "bar": "bg-lime",
        "accent": "text-lime",
        "image": "figma/images/image-001.jpg",
        "points": [
            "Advanced phonics and early reading",
            "Science exploration and discovery",
            "Physical education and movement",
            "Stronger numeracy foundations",
        ],
    },
    {
        "name": "KG 3",
        "ages": "4.10 – 5.9 years",
        "blurb": "Ready for the next stage with stronger literacy, numeracy, and values.",
        "bg": "bg-[#fffbeb]",
        "bar": "bg-[#f0c419]",
        "accent": "text-[#c99a00]",
        "image": "figma/images/image-004.jpg",
        "points": [
            "Seamless transition to primary school",
            "Advanced mathematics readiness",
            "Leadership and responsibility skills",
            "Character and etiquette education",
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
    {"title": "Language & Literacy", "text": "Phonics, vocabulary, and early reading confidence.", "color": "bg-mint"},
    {"title": "Mathematics", "text": "Number sense, patterns, and problem-solving through play.", "color": "bg-[#fff4ea]"},
    {"title": "Creative Arts", "text": "Drawing, crafts, and imaginative self-expression.", "color": "bg-[#fffbeb]"},
    {"title": "Music & Movement", "text": "Rhythm, coordination, and joyful physical activity.", "color": "bg-[#f4faea]"},
    {"title": "Arabic & Quran", "text": "Daily language practice and Quran foundations.", "color": "bg-mint"},
    {"title": "Social & Emotional", "text": "Manners, empathy, and positive friendships.", "color": "bg-[#ffe8ec]"},
    {"title": "Physical Development", "text": "Gross and fine motor skills for healthy growth.", "color": "bg-[#e8f0ff]"},
    {"title": "Science & Nature", "text": "Curiosity, observation, and hands-on discovery.", "color": "bg-[#f4faea]"},
]

DAILY_SCHEDULE = [
    {"time": "8:00 AM", "title": "Arrival & Free Play", "text": "Warm welcome and child-led exploration."},
    {"time": "8:45 AM", "title": "Circle Time", "text": "Songs, stories, and shared learning moments."},
    {"time": "9:30 AM", "title": "Core Learning", "text": "Phonics, literacy, math, and guided activities."},
    {"time": "10:30 AM", "title": "Snack & Outdoor Play", "text": "Healthy snack followed by active outdoor time."},
    {"time": "11:30 AM", "title": "Special Subjects", "text": "Arabic, Quran, art, music, or science."},
    {"time": "12:30 PM", "title": "Lunch Time", "text": "Shared meal with manners and social skills."},
    {"time": "1:30 PM", "title": "Dismissal / Daycare", "text": "Home time or extended care as arranged."},
]

CORE_VALUES = [
    {"title": "Love & Care", "text": "Every child is known, valued, and nurtured with warmth.", "color": "bg-[#ffe8ec]"},
    {"title": "Educational Excellence", "text": "Proven international programs delivered with intention.", "color": "bg-mint"},
    {"title": "Safety First", "text": "A secure campus and trained staff focused on wellbeing.", "color": "bg-[#e8f0ff]"},
    {"title": "Community", "text": "Strong partnerships between school, family, and child.", "color": "bg-[#f3eaff]"},
    {"title": "Integrity", "text": "Honest communication and values that guide every decision.", "color": "bg-[#fffbeb]"},
    {"title": "Innovation", "text": "Creative methods that keep learning joyful and effective.", "color": "bg-[#f4faea]"},
]

ADMISSION_STEPS = [
    {
        "step": "01",
        "title": "Submit Application",
        "text": "Complete the online application form with your child and family information.",
        "color": "bg-teal",
    },
    {
        "step": "02",
        "title": "Schedule Assessment",
        "text": "We will contact you to schedule a friendly assessment and school tour.",
        "color": "bg-orange",
    },
    {
        "step": "03",
        "title": "Submit Documents",
        "text": "Provide required documents including ID, birth certificate, and medical report.",
        "color": "bg-lime",
    },
    {
        "step": "04",
        "title": "Complete Payment",
        "text": "Pay the reservation fee to secure your child's place for the academic year.",
        "color": "bg-[#f0c419]",
    },
]

REQUIRED_DOCUMENTS = [
    "Saudi Citizenship Card / Family Card / Iqama",
    "Copy of Child's Birth Certificate",
    "Official Medical Report / Vaccination Record",
    "Eight Recent Passport-Size Photos",
    "Doctor's Report (as requested)",
]

FEE_ROWS = [
    {
        "program": "Nursery + KG 1",
        "reservation": "4,500",
        "first": "6,334",
        "second": "6,333",
        "third": "6,333",
        "total": "23,500",
    },
    {
        "program": "KG 2 + KG 3",
        "reservation": "4,500",
        "first": "6,667",
        "second": "6,667",
        "third": "6,666",
        "total": "24,500",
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
