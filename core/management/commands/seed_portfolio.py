from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.core.management.base import BaseCommand

from core.models import (
    Profile, SkillCategory, Skill, Project, Education, Certification,
)

FIXTURES_DIR = Path(settings.BASE_DIR) / "core" / "fixtures"


class Command(BaseCommand):
    help = "Seed the database with profile, skills, projects, education and certification data."

    def handle(self, *args, **options):
        self._seed_profile()
        self._seed_skills()
        self._seed_projects()
        self._seed_education()
        self._seed_certifications()
        self.stdout.write(self.style.SUCCESS("Sample data loaded. Edit details in /admin/."))

    # ------------------------------------------------------------------
    def _seed_profile(self):
        profile, _ = Profile.objects.update_or_create(
            id=1,
            defaults=dict(
                full_name="Bala Murugan K.",
                role_title="Back-End Developer",
                tagline="I build clean, data-driven web apps with Python, Django, React and a healthy respect for good schema design.",
                bio=(
                    "Computer Science graduate with hands-on experience building RESTful APIs, "
                    "authentication systems, and database-driven applications using Django and "
                    "Django REST Framework. Skilled in designing scalable server-side architectures "
                    "and integrating front-end interfaces with React."
                ),
                location="Tenkasi, Tamil Nadu, India",
                email="k.balamuruganzone@gmail.com",
                phone="+91 9585822812",
                github_url="https://github.com/BalaMurugan-K06",
                linkedin_url="https://linkedin.com/in/bala-murugan-k-09bm",
                resume_url="",
                available_for_hire=True,
            ),
        )

        # Attach the resume file from the bundled fixture, if not already set.
        resume_fixture = FIXTURES_DIR / "Bala_Murugan_Resume.docx"
        if resume_fixture.exists() and not profile.resume_file:
            with open(resume_fixture, "rb") as f:
                profile.resume_file.save("Bala_Murugan_Resume.docx", File(f), save=True)
        return profile

    # ------------------------------------------------------------------
    def _seed_skills(self):
        skill_data = {
            "Languages": [("Python", 90), ("JavaScript", 75), ("SQL", 80)],
            "Frameworks": [("Django", 88), ("Django REST Framework", 85), ("React.js", 78)],
            "Data & ML": [("MySQL", 82), ("TensorFlow", 70), ("OpenCV", 68)],
            "Tools & Auth": [("Git / GitHub", 85), ("JWT / OAuth", 78), ("Docker", 45)],
        }
        for order, (cat_name, skills) in enumerate(skill_data.items()):
            cat, _ = SkillCategory.objects.update_or_create(name=cat_name, defaults={"order": order})
            for s_order, (name, prof) in enumerate(skills):
                Skill.objects.update_or_create(
                    category=cat, name=name, defaults={"proficiency": prof, "order": s_order}
                )

    # ------------------------------------------------------------------
    def _seed_projects(self):
        projects = [
            dict(
                title="FlipClone",
                slug="flipclone",
                summary="Full-stack e-commerce platform with 15+ REST endpoints, JWT auth and role-based access control.",
                description=(
                    "A Flipkart-style storefront built end to end: product catalog, cart, checkout "
                    "and an admin-facing RBAC layer, with a React + Bootstrap frontend talking to a "
                    "Django REST Framework backend over a normalized MySQL schema."
                ),
                highlights=(
                    "Architected RESTful API with 15+ endpoints for product catalog, cart operations, order management, and user profiles using DRF\n"
                    "Implemented JWT-based authentication with refresh token rotation, session management, and role-based access control (Admin/Customer)\n"
                    "Designed normalized MySQL database schema with 8+ tables including users, products, categories, cart, orders, and inventory\n"
                    "Built responsive front-end with React components and Bootstrap, integrating with the back-end via Axios"
                ),
                tech_stack="Django, DRF, React, MySQL, JWT, Bootstrap, RBAC",
                github_url="https://github.com/BalaMurugan-K06/FlipClone",
                live_url="",
                is_featured=True,
                order=0,
                sample_code_language="python",
                sample_code=(
                    "class OrderViewSet(viewsets.ModelViewSet):\n"
                    "    \"\"\"Cart -> order flow with role-aware queryset filtering.\"\"\"\n"
                    "    serializer_class = OrderSerializer\n"
                    "    permission_classes = [IsAuthenticated]\n\n"
                    "    def get_queryset(self):\n"
                    "        user = self.request.user\n"
                    "        if user.role == \"admin\":\n"
                    "            return Order.objects.all().select_related(\"customer\")\n"
                    "        return Order.objects.filter(customer=user)\n\n"
                    "    def perform_create(self, serializer):\n"
                    "        cart = Cart.objects.get(customer=self.request.user)\n"
                    "        order = serializer.save(customer=self.request.user, total=cart.total)\n"
                    "        cart.items.all().delete()\n"
                    "        return order\n"
                ),
            ),
            dict(
                title="Villas Booking",
                slug="villas-booking",
                summary="A responsive villa rental web app with reusable React components and a full booking flow.",
                description=(
                    "Villa rental front-end with dynamic listing pages, filtering and a reservation "
                    "summary flow, focused on clean component architecture and UI/UX."
                ),
                highlights=(
                    "Built a responsive villa rental web application with reusable React component architecture\n"
                    "Developed dynamic property listing pages with villa cards showing images, pricing, location and availability\n"
                    "Implemented booking flow with date-range selection, filtering by location/price, and a reservation summary using React state management"
                ),
                tech_stack="React.js, HTML5, CSS3, Bootstrap",
                github_url="",
                live_url="",
                is_featured=False,
                order=1,
                sample_code_language="jsx",
                sample_code=(
                    "function VillaCard({ villa, onSelect }) {\n"
                    "  const isAvailable = villa.availability === \"open\";\n\n"
                    "  return (\n"
                    "    <div className=\"villa-card\" onClick={() => onSelect(villa.id)}>\n"
                    "      <img src={villa.image} alt={villa.name} />\n"
                    "      <h3>{villa.name}</h3>\n"
                    "      <p>{villa.location} &middot; ₹{villa.pricePerNight}/night</p>\n"
                    "      <span className={isAvailable ? \"badge-open\" : \"badge-booked\"}>\n"
                    "        {isAvailable ? \"Available\" : \"Booked\"}\n"
                    "      </span>\n"
                    "    </div>\n"
                    "  );\n"
                    "}\n"
                ),
            ),
            dict(
                title="Face Recognition & Authentication System",
                slug="face-recognition-authentication-system",
                summary="Real-time face detection and recognition system for identity verification.",
                description=(
                    "Combines OpenCV for live video capture and face detection with a TensorFlow/Keras "
                    "recognition model trained on a custom dataset, built to explore practical "
                    "security and computer-vision applications."
                ),
                highlights=(
                    "Built real-time face detection using OpenCV video capture and Haar Cascade classifiers\n"
                    "Implemented deep learning-based face recognition with TensorFlow/Keras models on a custom dataset\n"
                    "Developed face-matching logic against stored embeddings with configurable confidence thresholds"
                ),
                tech_stack="Python, OpenCV, TensorFlow",
                github_url="",
                live_url="",
                is_featured=False,
                order=2,
                sample_code_language="python",
                sample_code=(
                    "face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + \"haarcascade_frontalface_default.xml\")\n"
                    "model = tf.keras.models.load_model(\"face_embedding_model.h5\")\n\n"
                    "def recognize_face(frame, known_embeddings, threshold=0.6):\n"
                    "    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)\n"
                    "    faces = face_cascade.detectMultiScale(gray, 1.1, 5)\n\n"
                    "    for (x, y, w, h) in faces:\n"
                    "        face_img = cv2.resize(frame[y:y + h, x:x + w], (160, 160))\n"
                    "        embedding = model.predict(np.expand_dims(face_img, axis=0))[0]\n"
                    "        match, score = find_closest_match(embedding, known_embeddings)\n"
                    "        label = match if score >= threshold else \"Unknown\"\n"
                    "        cv2.putText(frame, label, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)\n"
                    "    return frame\n"
                ),
            ),
            dict(
                title="Movies Listing Website",
                slug="movies-listing-website",
                summary="Responsive movie catalog UI with a Bootstrap grid and mobile-friendly navigation.",
                description="A front-end practice project focused on a clean, browsable movie catalog.",
                highlights="Responsive UI with Bootstrap grid, movie cards, and mobile-friendly navigation",
                tech_stack="HTML5, CSS3, Bootstrap, JavaScript",
                github_url="",
                live_url="",
                is_featured=False,
                order=3,
            ),
            dict(
                title="Secure Password Generator",
                slug="secure-password-generator",
                summary="Python CLI tool for generating strong, customizable passwords.",
                description="A small utility covering character-set rules, configurable length, and secure randomness.",
                highlights="Python CLI tool using the secrets module with customizable length and character sets (uppercase, lowercase, digits, symbols)",
                tech_stack="Python",
                github_url="",
                live_url="",
                is_featured=False,
                order=4,
            ),
            dict(
                title="Contact Book Application",
                slug="contact-book-application",
                summary="File-based CRUD contact manager with persistent storage, no database required.",
                description="A classic CRUD app practicing clean data modelling and file-based persistence.",
                highlights="File-based CRUD system using Python JSON handling for persistent contact storage without a database",
                tech_stack="Python, JSON",
                github_url="",
                live_url="",
                is_featured=False,
                order=5,
            ),
        ]
        for p in projects:
            Project.objects.update_or_create(slug=p["slug"], defaults=p)

    # ------------------------------------------------------------------
    def _seed_education(self):
        education = [
            dict(
                degree="B.Sc Computer Science",
                institution="S.M.S College of Arts and Science, MK University, Virudhunagar",
                start_year="2022",
                end_year="2025",
                detail="85% — First Class with Distinction",
                order=0,
            ),
            dict(
                degree="Python Full Stack Developer (Certification Course)",
                institution="Login360, Coimbatore",
                start_year="Jul 2025",
                end_year="Dec 2025",
                detail="Intensive training in Python, Django, DRF, React & MySQL — see Certifications below",
                order=1,
            ),
        ]
        for e in education:
            Education.objects.update_or_create(
                degree=e["degree"], institution=e["institution"], defaults=e
            )

    # ------------------------------------------------------------------
    def _seed_certifications(self):
        cert, _ = Certification.objects.get_or_create(
            title="Python Full Stack Developer",
            issuer="Login360, Coimbatore",
            defaults=dict(
                certificate_no="LTE26PYFS162519829",
                issue_date="2026-01-02",
                description="6-month intensive training covering Python, Django, DRF, React, MySQL and modern web development; cleared all mock-interview stages.",
                order=0,
            ),
        )
        cert_fixture = FIXTURES_DIR / "python_fullstack_certificate.pdf"
        if cert_fixture.exists() and not cert.file:
            with open(cert_fixture, "rb") as f:
                cert.file.save("python_fullstack_certificate.pdf", File(f), save=True)
