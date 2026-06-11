import os
import shutil

# Directories
PROJECT_DIR = r"C:\Users\hi\.gemini\antigravity\scratch\greenworld"
BRAIN_DIR = r"C:\Users\hi\.gemini\antigravity\brain\e8f22a54-cf2b-40f4-b911-9b89f5e2d9a4"
IMAGES_DIR = os.path.join(PROJECT_DIR, "assets", "images")

# Ensure image directory exists
os.makedirs(IMAGES_DIR, exist_ok=True)

# Copy the newly generated images to the assets directory with clean names
img_mappings = {
    "villa_landscaping_premium_1779458901227.png": "villa_landscaping_premium.png",
    "nursery_greenhouse_luxury_1779458925641.png": "nursery_greenhouse_luxury.png",
    "commercial_biophilic_office_1779458941988.png": "commercial_biophilic_office.png"
}

for src_name, dest_name in img_mappings.items():
    src_path = os.path.join(BRAIN_DIR, src_name)
    dest_path = os.path.join(IMAGES_DIR, dest_name)
    if os.path.exists(src_path):
        shutil.copy(src_path, dest_path)
        print(f"Copied {src_name} to {dest_name}")
    else:
        print(f"Warning: Source image {src_path} not found.")

# Shared HTML Template Layouts
HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} | GREENWORLD Premium Landscaping</title>
    <meta name="description" content="{desc}">
    <link rel="stylesheet" href="styles.css">
    <!-- Google Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&family=Outfit:wght@300;400;500;600;700&display=swap" rel="stylesheet">
</head>
<body>

    <!-- Loader Transition -->
    <div id="loader">
        <div class="loader-text">GREENWORLD</div>
    </div>

    <!-- Sticky Navigation -->
    <header class="navbar {header_class}">
        <div class="container">
            <a href="index.html" class="logo">GREENWORLD</a>
            <nav>
                <ul class="nav-links">
                    <li><a href="index.html" class="{active_home}">Home</a></li>
                    <li><a href="about.html" class="{active_about}">About</a></li>
                    <li><a href="services.html" class="{active_services}">Services</a></li>
                    <li><a href="showcase.html" class="{active_showcase}">Showcase</a></li>
                    <li><a href="contact.html" class="{active_contact}">Contact</a></li>
                </ul>
            </nav>
            <a href="get-quote.html" class="btn btn-nav">Get Quote</a>
            <button class="menu-toggle">☰</button>
        </div>
    </header>

    <main>
        {main_content}
    </main>

    <!-- Unified Footer -->
    <footer class="footer">
        <div class="container">
            <div class="footer-grid">
                <div>
                    <a href="index.html" class="footer-logo">GREENWORLD</a>
                    <p class="footer-desc">Crafting premium, eco-friendly landscapes and outdoor living spaces for luxury residential and commercial properties.</p>
                    <div class="footer-socials">
                        <a href="#" class="social-link">Instagram</a>
                        <a href="#" class="social-link">LinkedIn</a>
                        <a href="#" class="social-link">Pinterest</a>
                    </div>
                </div>
                <div>
                    <h4>Services</h4>
                    <ul class="footer-links">
                        <li><a href="landscape-design.html">Landscape Design</a></li>
                        <li><a href="villa-landscaping.html">Villa Landscaping</a></li>
                        <li><a href="commercial-landscaping.html">Commercial Landscapes</a></li>
                        <li><a href="terrace-gardens.html">Terrace Gardens</a></li>
                        <li><a href="indoor-plants.html">Indoor Plants</a></li>
                    </ul>
                </div>
                <div>
                    <h4>Explore</h4>
                    <ul class="footer-links">
                        <li><a href="about.html">About Us</a></li>
                        <li><a href="showcase.html">Project Showcase</a></li>
                        <li><a href="gallery.html">Visual Gallery</a></li>
                        <li><a href="careers.html">Careers</a></li>
                        <li><a href="blog.html">Journal</a></li>
                    </ul>
                </div>
                <div>
                    <h4>Connect</h4>
                    <ul class="footer-links">
                        <li><a href="contact.html">Contact Us</a></li>
                        <li><a href="book-consultation.html">Book Consultation</a></li>
                        <li><a href="get-quote.html">Request Quote</a></li>
                        <li><a href="faq.html">FAQ</a></li>
                    </ul>
                </div>
            </div>
            <div class="footer-bottom">
                <p>&copy; 2026 GREENWORLD. All rights reserved. | <a href="privacy-policy.html">Privacy Policy</a> | <a href="terms.html">Terms & Conditions</a></p>
            </div>
        </div>
    </footer>

    <!-- GSAP Libraries & Smooth Scroll -->
    <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/gsap.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/ScrollTrigger.min.js"></script>
    <script src="main.js"></script>
</body>
</html>
"""

# Unique Content definitions for all 26 pages
PAGES_CONTENT = {}

# 1. HOME PAGE
PAGES_CONTENT["index.html"] = {
    "title": "Home",
    "desc": "GREENWORLD is a luxury landscaping and environmental architecture firm. Explore premium garden designs, terrace gardens, and villa landscaping solutions.",
    "main_content": """
        <!-- Hero Section -->
        <section class="hero">
            <img src="assets/images/hero_landscape_1779252854233.png" alt="Luxury Villa Landscape" class="hero-bg">
            <div class="hero-overlay"></div>
            <div class="container hero-content">
                <span class="hero-subtitle">ELEGANT BOTANICAL ARCHITECTURE</span>
                <h1>Nature's Elegance,<br>Perfected.</h1>
                <p>Bespoke landscape design and premium environmental artistry for those who appreciate fine outdoor living.</p>
                <div class="hero-actions">
                    <a href="book-consultation.html" class="btn btn-primary">Book Consultation</a>
                    <a href="showcase.html" class="btn btn-outline" style="color: var(--color-off-white); border-color: var(--color-off-white);">View Portfolio</a>
                </div>
            </div>
        </section>

        <!-- Philosophy Section -->
        <section class="section bg-beige">
            <div class="container split-layout">
                <div class="split-content fade-up">
                    <span class="section-subtitle">OUR PHILOSOPHY</span>
                    <h2>Redefining Outdoor Luxury</h2>
                    <p>At GREENWORLD, we believe your outdoor space should be a seamless, breathing extension of your architectural vision. We don't just plant gardens; we sculpt living environments that evoke tranquility, prestige, and biophilic harmony.</p>
                    <p>From private luxury villa lawns to serene penthouse terrace sanctuaries, our team of master landscape designers and horticulturists brings meticulous attention to every contour, leaf, and limestone pathway.</p>
                    <a href="about.html" class="btn btn-outline" style="margin-top: 1rem;">Discover Our Story</a>
                </div>
                <div class="image-reveal fade-up">
                    <img src="assets/images/garden_design_1779252909196.png" alt="Sleek Modern Garden" style="width: 100%; height: 500px;">
                </div>
            </div>
        </section>

        <!-- Before/After Showcase Section -->
        <section class="section">
            <div class="container text-center" style="margin-bottom: 4rem;">
                <span class="section-subtitle">THE TRANSFORMATION</span>
                <h2>Before & After Showcase</h2>
                <p style="margin: 0 auto;">Drag the slider to see how we transformed an arid courtyard into a luxury biophilic oasis.</p>
            </div>
            <div class="container slider-container-wrapper">
                <div class="before-after-slider">
                    <!-- Before Image -->
                    <img src="assets/images/service_1_1779252450083.png" alt="Before landscaping" class="slider-image before-image">
                    <!-- After Image container -->
                    <div class="after-image-container">
                        <img src="assets/images/hero_landscape_1779252854233.png" alt="After landscaping" class="slider-image after-image">
                    </div>
                    <!-- Slider Handle -->
                    <div class="slider-handle">
                        <div class="handle-line"></div>
                        <div class="handle-circle">↔</div>
                    </div>
                </div>
            </div>
        </section>

        <!-- Featured Services Grid -->
        <section class="section bg-forest text-off-white">
            <div class="container">
                <div class="section-header text-center fade-up">
                    <span class="section-subtitle" style="color: var(--color-lime);">CURATED GREENERY SERVICES</span>
                    <h2 style="color: var(--color-off-white);">Our Premium Offerings</h2>
                    <p style="margin: 0 auto; color: var(--color-sage);">Comprehensive high-end landscape architecture designed to elevate modern lifestyles.</p>
                </div>
                <div class="services-grid">
                    <!-- Card 1 -->
                    <div class="service-card" onclick="window.location.href='landscape-design.html'">
                        <img src="assets/images/hero_landscape_1779252854233.png" alt="Landscape Design">
                        <div class="service-card-overlay">
                            <h3>Landscape Design</h3>
                            <p>Bespoke environmental layouts tailored to your property's topography.</p>
                        </div>
                    </div>
                    <!-- Card 2 -->
                    <div class="service-card" onclick="window.location.href='villa-landscaping.html'">
                        <img src="assets/images/villa_landscaping_premium.png" alt="Villa Landscaping">
                        <div class="service-card-overlay">
                            <h3>Villa Landscaping</h3>
                            <p>Luxury residential outdoor design integrating pools, decks, and flora.</p>
                        </div>
                    </div>
                    <!-- Card 3 -->
                    <div class="service-card" onclick="window.location.href='terrace-gardens.html'">
                        <img src="assets/images/terrace_garden_1779252927946.png" alt="Terrace Gardens">
                        <div class="service-card-overlay">
                            <h3>Terrace Gardens</h3>
                            <p>Elevated penthouse garden retreats and lightweight rooftop greenery.</p>
                        </div>
                    </div>
                    <!-- Card 4 -->
                    <div class="service-card" onclick="window.location.href='indoor-plants.html'">
                        <img src="assets/images/indoor_plants_1779252871509.png" alt="Indoor Plants">
                        <div class="service-card-overlay">
                            <h3>Indoor Plant Design</h3>
                            <p>Biophilic plant installations, air purification, and interior styling.</p>
                        </div>
                    </div>
                    <!-- Card 5 -->
                    <div class="service-card" onclick="window.location.href='commercial-landscaping.html'">
                        <img src="assets/images/commercial_biophilic_office.png" alt="Commercial Landscapes">
                        <div class="service-card-overlay">
                            <h3>Commercial Spaces</h3>
                            <p>Eco-friendly campus landscapes, corporate plazas, and plant walls.</p>
                        </div>
                    </div>
                    <!-- Card 6 -->
                    <div class="service-card" onclick="window.location.href='plant-store.html'">
                        <img src="assets/images/nursery_greenhouse_luxury.png" alt="Plant Store">
                        <div class="service-card-overlay">
                            <h3>Plant Store & Nursery</h3>
                            <p>Browse rare collector plants and bespoke, premium clay planters.</p>
                        </div>
                    </div>
                </div>
                <div class="text-center" style="margin-top: 4rem;">
                    <a href="services.html" class="btn btn-outline" style="color: var(--color-lime); border-color: var(--color-lime);">Explore All Services</a>
                </div>
            </div>
        </section>

        <!-- Selected Projects Portfolio -->
        <section class="section">
            <div class="container">
                <div class="section-header split-layout fade-up">
                    <div>
                        <span class="section-subtitle">FEATURED PORTFOLIO</span>
                        <h2>Bespoke Creations</h2>
                    </div>
                    <div style="text-align: right;">
                        <a href="showcase.html" class="btn btn-outline">All Projects</a>
                    </div>
                </div>
                <div class="projects-featured-grid">
                    <div class="project-featured-card fade-up">
                        <div class="project-img-wrapper">
                            <img src="assets/images/villa_landscaping_premium.png" alt="Oakridge Estate">
                        </div>
                        <div class="project-info">
                            <span class="project-tag">Villa Landscaping</span>
                            <h3>The Oakridge Estate</h3>
                            <p>A grand minimalist residential estate in Beverly Hills integrating structural boxwood hedges, clean water lines, and twilight lighting.</p>
                            <a href="case-studies.html" class="project-link">View Case Study</a>
                        </div>
                    </div>
                    <div class="project-featured-card fade-up">
                        <div class="project-img-wrapper">
                            <img src="assets/images/commercial_biophilic_office.png" alt="Biophilic Office">
                        </div>
                        <div class="project-info">
                            <span class="project-tag">Commercial Landscaping</span>
                            <h3>Biophilic Corporate Plaza</h3>
                            <p>A vertical green oasis and corporate garden designed to purify air, promote mental clarity, and cool the building envelope.</p>
                            <a href="case-studies.html" class="project-link">View Case Study</a>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <!-- Testimonials Carousel Section -->
        <section class="section bg-beige">
            <div class="container text-center fade-up" style="margin-bottom: 4rem;">
                <span class="section-subtitle">CLIENT EXPERIENCE</span>
                <h2>What Elite Clients Say</h2>
            </div>
            <div class="container testimonial-slider-container fade-up">
                <div class="testimonial-slider">
                    <div class="testimonial-slide active">
                        <p class="testimonial-quote">"GREENWORLD transformed our rooftop penthouse into an absolute forest oasis. The microclimate engineering was superb, and the plant selections withstand the coastal winds beautifully. Meticulous execution!"</p>
                        <span class="testimonial-author">Lady Evelyn Sterling</span>
                        <span class="testimonial-company">Bel Air Residential Client</span>
                    </div>
                    <div class="testimonial-slide">
                        <p class="testimonial-quote">"Their landscape architecture perfectly complemented the mid-century modern lines of our villa. The before/after difference is staggering. GREENWORLD represents the peak of outdoor luxury."</p>
                        <span class="testimonial-author">Marc Jacobs</span>
                        <span class="testimonial-company">Venture Capitalist & Estate Owner</span>
                    </div>
                    <div class="testimonial-slide">
                        <p class="testimonial-quote">"Our employees are in love with the biophilic lobby vertical walls. GREENWORLD's weekly maintenance team handles pruning and irrigation checks with zero noise. Absolute professionals."</p>
                        <span class="testimonial-author">Director of Facilities</span>
                        <span class="testimonial-company">Omni Tech HQ</span>
                    </div>
                </div>
                <div class="slider-controls">
                    <button class="slider-dot active" onclick="setSlide(0)"></button>
                    <button class="slider-dot" onclick="setSlide(1)"></button>
                    <button class="slider-dot" onclick="setSlide(2)"></button>
                </div>
            </div>
        </section>

        <!-- Journal Preview Section -->
        <section class="section">
            <div class="container">
                <div class="section-header text-center fade-up">
                    <span class="section-subtitle">THE JOURNAL</span>
                    <h2>Greenery Design Trends</h2>
                </div>
                <div class="blog-grid">
                    <div class="blog-card fade-up">
                        <img src="assets/images/indoor_plants_1779252871509.png" alt="Indoor plants in pots">
                        <div class="blog-card-content">
                            <span class="blog-date">May 18, 2026</span>
                            <h3>The Art of Biophilic Interior Layouts</h3>
                            <p>How structural fiddle leaf figs and custom drainage troughs can purify office spaces and boost cognitive focus.</p>
                            <a href="blog.html" class="read-more">Read Journal</a>
                        </div>
                    </div>
                    <div class="blog-card fade-up">
                        <img src="assets/images/terrace_garden_1779252927946.png" alt="Rooftop garden terrace">
                        <div class="blog-card-content">
                            <span class="blog-date">May 12, 2026</span>
                            <h3>Roof Terrace Load & Wind Engineering</h3>
                            <p>Key architectural guidelines for installing structural soil matrices and windbreaks on luxury penthouse high-rises.</p>
                            <a href="blog.html" class="read-more">Read Journal</a>
                        </div>
                    </div>
                    <div class="blog-card fade-up">
                        <img src="assets/images/garden_design_1779252909196.png" alt="Winding pathways">
                        <div class="blog-card-content">
                            <span class="blog-date">May 05, 2026</span>
                            <h3>Water Walls & Custom Acoustic Basins</h3>
                            <p>Integrating running water streams into modern urban courtyards to cancel city ambient hums and create peaceful sanctuaries.</p>
                            <a href="blog.html" class="read-more">Read Journal</a>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <!-- Consultation Inquiry Banner -->
        <section class="section bg-forest text-off-white" style="padding: 6rem 0;">
            <div class="container text-center fade-up" style="max-width: 800px;">
                <span class="section-subtitle" style="color: var(--color-lime);">BEGIN YOUR TRANSFORMATION</span>
                <h2 style="color: var(--color-off-white); margin-bottom: 2rem;">Ready to Elevate Your Living Environment?</h2>
                <p style="margin: 0 auto 3rem; color: var(--color-sage); font-size: 1.2rem;">Book a private walkthrough with our lead landscape architect to analyze your terrain, light angles, and architectural style.</p>
                <div style="display: flex; justify-content: center; gap: 1.5rem; flex-wrap: wrap;">
                    <a href="book-consultation.html" class="btn btn-primary" style="background-color: var(--color-lime); color: var(--color-forest);">Book Consultation</a>
                    <a href="get-quote.html" class="btn btn-outline" style="color: var(--color-off-white); border-color: var(--color-off-white);">Get Custom Proposal</a>
                </div>
            </div>
        </section>
    """
}

# 2. ABOUT US
PAGES_CONTENT["about.html"] = {
    "title": "About Us",
    "desc": "Discover GREENWORLD's rich heritage, professional horticultural craftsmanship, core biophilic values, and leadership team.",
    "main_content": """
        <!-- Page Hero -->
        <section class="page-hero" style="background-image: linear-gradient(to bottom, rgba(26, 59, 43, 0.6), rgba(28, 28, 26, 0.7)), url('assets/images/about_image_1779252433915.png');">
            <div class="container fade-up">
                <span class="page-hero-subtitle">ABOUT GREENWORLD</span>
                <h1>Our Heritage & Craft</h1>
                <p>Sculpting bespoke ecological sanctuaries for premium lifestyles since 2010.</p>
            </div>
        </section>

        <!-- Heritage details -->
        <section class="section">
            <div class="container split-layout">
                <div class="image-collage fade-up">
                    <img src="assets/images/hero_landscape_1779252854233.png" alt="Luxury landscape grounds" class="img-tall" style="border-radius: 8px;">
                    <img src="assets/images/indoor_plants_1779252871509.png" alt="Botanical office layout" class="img-short" style="border-radius: 8px; margin-top: 1rem;">
                    <img src="assets/images/terrace_garden_1779252927946.png" alt="Penthouse garden path" class="img-short" style="border-radius: 8px; margin-top: 1rem;">
                </div>
                <div class="story-content fade-up">
                    <span class="section-subtitle">THE BOTANICAL LEGACY</span>
                    <h2>Rooted in Architectural Harmony</h2>
                    <p>GREENWORLD was founded on a singular architectural thesis: that modern human structures should coexist seamlessly with organic botanical environments. We believe that concrete, steel, and glass find their truest form when surrounded by living, breathing greenery.</p>
                    <p>Our journey began as a boutique nursery consulting in luxury estates in southern California. Over the years, we expanded into a full-scale environmental design and construction group, employing award-winning master horticulturists, structural engineers, and irrigation architects.</p>
                    <p>Every tree we place, pathway we carve, and water wall we build is treated as a long-term artistic installation. We engineer our soils, custom-mix our fertilization profiles, and selectively breed hardy specimen trees to ensure your landscape thrives for decades.</p>
                    
                    <div class="stats-grid">
                        <div class="stat-item">
                            <h3>16+</h3>
                            <p>Years of Artistry</p>
                        </div>
                        <div class="stat-item">
                            <h3>300+</h3>
                            <p>Luxury Projects</p>
                        </div>
                        <div class="stat-item">
                            <h3>42</h3>
                            <p>Design Awards</p>
                        </div>
                        <div class="stat-item">
                            <h3>100%</h3>
                            <p>Eco-Conscious Integration</p>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <!-- Core Values Section -->
        <section class="section bg-forest text-off-white">
            <div class="container">
                <div class="section-header text-center fade-up">
                    <span class="section-subtitle" style="color: var(--color-lime);">OUR FOUNDATIONS</span>
                    <h2 style="color: var(--color-off-white);">What Governs Our Designs</h2>
                </div>
                <div class="values-grid">
                    <div class="value-card fade-up">
                        <div class="value-number">01</div>
                        <h3>Ecological Stewardship</h3>
                        <p>We respect local ecosystems. Our designs incorporate native drought-tolerant species, minimize artificial runoff, and enrich local biodiversity.</p>
                    </div>
                    <div class="value-card fade-up">
                        <div class="value-number">02</div>
                        <h3>Structural Integrity</h3>
                        <p>Landscaping is not just visual. We engineer sophisticated drainage, calculate rooftop load limits, and analyze slope retention thoroughly.</p>
                    </div>
                    <div class="value-card fade-up">
                        <div class="value-number">03</div>
                        <h3>Client Centric Discretion</h3>
                        <p>We work with estate owners and high-end corporates. We maintain absolute privacy, clean worksites, and highly responsive communications.</p>
                    </div>
                </div>
            </div>
        </section>

        <!-- Team Section -->
        <section class="section">
            <div class="container">
                <div class="section-header text-center fade-up">
                    <span class="section-subtitle">THE VISIONARIES</span>
                    <h2>Meet the Senior Directors</h2>
                </div>
                <div class="team-grid">
                    <div class="team-card fade-up">
                        <div class="team-img-wrapper">
                            <div style="background-color: var(--color-beige); width: 100%; height: 350px; display: flex; align-items: center; justify-content: center; font-size: 3rem; color: var(--color-forest);">HA</div>
                        </div>
                        <h3>Marcus Vance</h3>
                        <span>Senior Landscape Architect</span>
                        <p>Graduate of Harvard GSD, specializing in integrating concrete structures with minimalist plant arrays.</p>
                    </div>
                    <div class="team-card fade-up">
                        <div class="team-img-wrapper">
                            <div style="background-color: var(--color-beige); width: 100%; height: 350px; display: flex; align-items: center; justify-content: center; font-size: 3rem; color: var(--color-forest);">SH</div>
                        </div>
                        <h3>Dr. Clara Thorne</h3>
                        <span>Head of Horticulture & Soil Science</span>
                        <p>Ph.D. in Botany, ensuring that microclimate soils, fertilization, and plant health are structurally sound.</p>
                    </div>
                    <div class="team-card fade-up">
                        <div class="team-img-wrapper">
                            <div style="background-color: var(--color-beige); width: 100%; height: 350px; display: flex; align-items: center; justify-content: center; font-size: 3rem; color: var(--color-forest);">ES</div>
                        </div>
                        <h3>Julian Grey</h3>
                        <span>Director of Rooftop Systems</span>
                        <p>Expert in urban rooftop wind breaks, structural load ratings, and lightweight subsoil engineering.</p>
                    </div>
                </div>
            </div>
        </section>
    """
}

# 3. SERVICES OVERVIEW
PAGES_CONTENT["services.html"] = {
    "title": "Services",
    "desc": "GREENWORLD offers 10 premium landscaping services including villa gardening, commercial plaza design, penthouse terrace installation, and biophilic indoor plants.",
    "main_content": """
        <!-- Page Hero -->
        <section class="page-hero" style="background-image: linear-gradient(to bottom, rgba(26, 59, 43, 0.6), rgba(28, 28, 26, 0.7)), url('assets/images/hero_landscape_1779252854233.png');">
            <div class="container fade-up">
                <span class="page-hero-subtitle">OUR CAPABILITIES</span>
                <h1>Landscape Architecture & Greenery</h1>
                <p>Curated botanical design, construction, and estate care programs for discerning spaces.</p>
            </div>
        </section>

        <!-- Services Alternating Rows -->
        <section class="section">
            <div class="container">
                
                <!-- Service 1 -->
                <div class="services-row-item fade-up">
                    <div class="services-row-img">
                        <img src="assets/images/hero_landscape_1779252854233.png" alt="Landscape design drawings">
                    </div>
                    <div class="services-row-content">
                        <span class="services-row-num">01</span>
                        <h2>Landscape Design</h2>
                        <p>Bespoke topography plans, 3D renderings, and environmental blueprints. We analyze shade angles, local wind currents, and architectural views to create a custom environmental master plan.</p>
                        <ul class="features-checklist">
                            <li>Solar & Wind Analysis</li>
                            <li>Interactive 3D Walkthroughs</li>
                            <li>Water Flow & Drainage Design</li>
                        </ul>
                        <a href="landscape-design.html" class="btn btn-outline">Explore Design Details</a>
                    </div>
                </div>

                <!-- Service 2 -->
                <div class="services-row-item fade-up">
                    <div class="services-row-img">
                        <img src="assets/images/garden_design_1779252909196.png" alt="Garden design flowers">
                    </div>
                    <div class="services-row-content">
                        <span class="services-row-num">02</span>
                        <h2>Garden Design</h2>
                        <p>Selecting and arranging flora arrays for harmonious seasonal color. We craft organic gravel paths, borders, decorative shrub screens, and custom flower beds suited for your specific climate.</p>
                        <ul class="features-checklist">
                            <li>Seasonal Color Rotation</li>
                            <li>Perennial & Evergreen Blends</li>
                            <li>Accent Focal Specimens</li>
                        </ul>
                        <a href="garden-design.html" class="btn btn-outline">Explore Garden Details</a>
                    </div>
                </div>

                <!-- Service 3 -->
                <div class="services-row-item fade-up">
                    <div class="services-row-img">
                        <img src="assets/images/villa_landscaping_premium.png" alt="Luxury villa lawn pool">
                    </div>
                    <div class="services-row-content">
                        <span class="services-row-num">03</span>
                        <h2>Villa Landscaping</h2>
                        <p>Comprehensive estate landscaping merging modern architectural lines with luxury flora. We integrate pools, outdoor kitchens, concrete decks, structural privacy hedges, and mood-lit pathways.</p>
                        <ul class="features-checklist">
                            <li>Estate Driveways & Porticos</li>
                            <li>Integrated Poolside Hedges</li>
                            <li>Outdoor Living Lounges</li>
                        </ul>
                        <a href="villa-landscaping.html" class="btn btn-outline">Explore Villa Details</a>
                    </div>
                </div>

                <!-- Service 4 -->
                <div class="services-row-item fade-up">
                    <div class="services-row-img">
                        <img src="assets/images/commercial_biophilic_office.png" alt="Corporate office lobby plants">
                    </div>
                    <div class="services-row-content">
                        <span class="services-row-num">04</span>
                        <h2>Commercial Landscaping</h2>
                        <p>Elevating corporate campuses, retail plazas, and public green zones. Our designs prioritize biophilia, lowering HVAC cooling costs with plant shade, and meeting strict municipal requirements.</p>
                        <ul class="features-checklist">
                            <li>Corporate Plaza Plantings</li>
                            <li>Low-Impact Drainage Zones</li>
                            <li>Industrial Green Accents</li>
                        </ul>
                        <a href="commercial-landscaping.html" class="btn btn-outline">Explore Commercial Details</a>
                    </div>
                </div>

                <!-- Service 5 -->
                <div class="services-row-item fade-up">
                    <div class="services-row-img">
                        <img src="assets/images/terrace_garden_1779252927946.png" alt="Penthouse roof terrace">
                    </div>
                    <div class="services-row-content">
                        <span class="services-row-num">05</span>
                        <h2>Terrace Gardens</h2>
                        <p>Urban rooftop engineering. We specialize in analyzing roof structural capacities, installing root barriers, modern drainage tiles, lightweight custom soil compounds, and automated smart drip lines.</p>
                        <ul class="features-checklist">
                            <li>Rooftop Load Calculations</li>
                            <li>Wind Break Plant Barriers</li>
                            <li>Lightweight Grow Mediums</li>
                        </ul>
                        <a href="terrace-gardens.html" class="btn btn-outline">Explore Terrace Details</a>
                    </div>
                </div>

                <!-- Service 6 -->
                <div class="services-row-item fade-up">
                    <div class="services-row-img">
                        <img src="assets/images/indoor_plants_1779252871509.png" alt="Indoor plants vertical wall">
                    </div>
                    <div class="services-row-content">
                        <span class="services-row-num">06</span>
                        <h2>Indoor Plants & Walls</h2>
                        <p>Injecting biophilic oxygenation into offices and luxury living spaces. We design custom modular green walls, select healthy structural indoor trees, and match plant types to internal lighting levels.</p>
                        <ul class="features-checklist">
                            <li>Irrigated Vertical Green Walls</li>
                            <li>Low-Light Botanical Curation</li>
                            <li>Acoustic Softening Foliage</li>
                        </ul>
                        <a href="indoor-plants.html" class="btn btn-outline">Explore Indoor Details</a>
                    </div>
                </div>

                <!-- Service 7 -->
                <div class="services-row-item fade-up">
                    <div class="services-row-img">
                        <img src="assets/images/garden_design_1779252909196.png" alt="Evergreen shrubs and trees">
                    </div>
                    <div class="services-row-content">
                        <span class="services-row-num">07</span>
                        <h2>Outdoor Plants</h2>
                        <p>Selecting, delivering, and planting matured trees, specimen shrubs, and flowering groundcovers that thrive naturally in your microclimate, reducing water waste.</p>
                        <ul class="features-checklist">
                            <li>Specimen Tree Selection</li>
                            <li>Native Botanical Sourcing</li>
                            <li>Hardy Growth Guarantee</li>
                        </ul>
                        <a href="outdoor-plants.html" class="btn btn-outline">Explore Plant Details</a>
                    </div>
                </div>

                <!-- Service 8 -->
                <div class="services-row-item fade-up">
                    <div class="services-row-img">
                        <img src="assets/images/nursery_greenhouse_luxury.png" alt="Botanical greenhouse interior">
                    </div>
                    <div class="services-row-content">
                        <span class="services-row-num">08</span>
                        <h2>The Nursery</h2>
                        <p>Our private state-of-the-art nursery and greenhouse facility where we propagate exotic, architectural, and native plant specimens specifically chosen for our project clients.</p>
                        <ul class="features-checklist">
                            <li>Private Client Showings</li>
                            <li>Rare Botanical Propagation</li>
                            <li>Acclimatization Greenhouse</li>
                        </ul>
                        <a href="nursery.html" class="btn btn-outline">Explore Nursery Details</a>
                    </div>
                </div>

                <!-- Service 9 -->
                <div class="services-row-item fade-up">
                    <div class="services-row-img">
                        <img src="assets/images/indoor_plants_1779252871509.png" alt="Planters and clay pots">
                    </div>
                    <div class="services-row-content">
                        <span class="services-row-num">09</span>
                        <h2>Plant Store</h2>
                        <p>A digital and physical retail boutique offering handpicked specimen plants, customized soil profiles, high-end terracotta and clay planters, and organic botanical nutrients.</p>
                        <ul class="features-checklist">
                            <li>Curated Specimen Catalog</li>
                            <li>Handcrafted Clay Planters</li>
                            <li>Organic Flora Micro-Nutrients</li>
                        </ul>
                        <a href="plant-store.html" class="btn btn-outline">Visit Plant Store</a>
                    </div>
                </div>

                <!-- Service 10 -->
                <div class="services-row-item fade-up">
                    <div class="services-row-img">
                        <img src="assets/images/commercial_landscape_1779252891896.png" alt="Landscape pruning maintenance">
                    </div>
                    <div class="services-row-content">
                        <span class="services-row-num">10</span>
                        <h2>Maintenance Services</h2>
                        <p>Providing professional, white-glove landscape care. Our weekly/monthly botanical care programs include soil pH balance testing, selective pruning, irrigation audits, and health monitoring.</p>
                        <ul class="features-checklist">
                            <li>Weekly Estate Pruning</li>
                            <li>Automated Irrigation Audits</li>
                            <li>Soil Nutrition Adjustments</li>
                        </ul>
                        <a href="maintenance-services.html" class="btn btn-outline">Explore Maintenance Details</a>
                    </div>
                </div>

            </div>
        </section>

        <!-- Our Process -->
        <section class="section bg-beige">
            <div class="container">
                <div class="section-header text-center fade-up">
                    <span class="section-subtitle">THE BLUEPRINT</span>
                    <h2>Our Methodical Process</h2>
                </div>
                <div class="process-steps">
                    <div class="step-card fade-up">
                        <span class="step-num">01</span>
                        <h3>Discovery & Site Survey</h3>
                        <p>We analyze soil composition, drainage currents, solar exposure, and wind vectors on your site.</p>
                    </div>
                    <div class="step-card fade-up">
                        <span class="step-num">02</span>
                        <h3>Design & 3D Renderings</h3>
                        <p>Our architects create interactive 3D visualizations, material boards, and detailed planting grids.</p>
                    </div>
                    <div class="step-card fade-up">
                        <span class="step-num">03</span>
                        <h3>Execution & Planting</h3>
                        <p>Meticulous excavation, structural drainage, masonry paths, and placement of acclimatized flora.</p>
                    </div>
                    <div class="step-card fade-up">
                        <span class="step-num">04</span>
                        <h3>Weekly Botanical Care</h3>
                        <p>Our senior horticulturists audit fertilizer ratios, adjust smart watering timers, and trim growth.</p>
                    </div>
                </div>
            </div>
        </section>
    """
}

# 4. SERVICE SUBPAGE: LANDSCAPE DESIGN
PAGES_CONTENT["landscape-design.html"] = {
    "title": "Landscape Design & Architecture",
    "desc": "Bespoke landscape design and environmental blueprints. We offer 3D visualizations, terrain leveling, and structural outdoor layouts.",
    "main_content": """
        <section class="page-hero" style="background-image: linear-gradient(to bottom, rgba(26, 59, 43, 0.6), rgba(28, 28, 26, 0.7)), url('assets/images/hero_landscape_1779252854233.png');">
            <div class="container fade-up">
                <span class="page-hero-subtitle">INDIVIDUAL SERVICE</span>
                <h1>Landscape Design</h1>
                <p>Architectural layout blueprints, contour shaping, and advanced site-planning rendering.</p>
            </div>
        </section>

        <section class="section">
            <div class="container split-layout">
                <div class="split-content fade-up">
                    <h2>Mastering Terrain & Topography</h2>
                    <p>Great landscaping begins with a thorough understanding of the physical environment. Before selecting plants, our design architects measure your property's topography, analyze water run-off channels, map sunlight levels throughout the year, and study wind exposures.</p>
                    <p>We combine digital rendering technology with classical hand sketching. Clients receive accurate, full-color 3D walkthroughs that show exactly how their estate, villa, or commercial entry will look under varying twilight and daytime light settings.</p>
                    <p>We coordinate closely with your building architects and interior designers to ensure that outdoor paths align with window sights, deck levels flow naturally from living room thresholds, and outdoor light profiles mirror indoor themes.</p>
                    <a href="get-quote.html" class="btn btn-primary" style="margin-top: 1.5rem;">Request Design Proposal</a>
                </div>
                <div class="image-reveal fade-up">
                    <img src="assets/images/service_2_1779252466400.png" alt="Landscape design draft" style="width: 100%; height: 500px; border-radius: 8px;">
                </div>
            </div>
        </section>

        <section class="section bg-beige">
            <div class="container">
                <div class="section-header text-center fade-up">
                    <span class="section-subtitle">THE MATERIALS</span>
                    <h2>Our Selected Architectural Palette</h2>
                    <p style="margin: 0 auto;">We pair architectural plant placements with premium structural hardscape elements.</p>
                </div>
                <div class="materials-grid">
                    <div class="material-item fade-up">
                        <h3>Premium Stone Masonry</h3>
                        <p>We source local limestone, slate, and travertine slabs for paving stones that maintain their traction and elegance in rain or heat.</p>
                    </div>
                    <div class="material-item fade-up">
                        <h3>Structural Teak & Cedar</h3>
                        <p>Sustainably harvested structural woods used for pergolas, privacy screens, and customized plant troughs.</p>
                    </div>
                    <div class="material-item fade-up">
                        <h3>Acoustic Water Walls</h3>
                        <p>Polished slate water walls with copper basins that emit a gentle, cooling rumble to create a private acoustic boundary.</p>
                    </div>
                    <div class="material-item fade-up">
                        <h3>Dimmable Low-Voltage LEDs</h3>
                        <p>Warm brass lighting tubes designed to accent tree bark textures and uplight structural foliage patterns at night.</p>
                    </div>
                </div>
            </div>
        </section>
    """
}

# 5. SERVICE SUBPAGE: GARDEN DESIGN
PAGES_CONTENT["garden-design.html"] = {
    "title": "Garden Design",
    "desc": "Curated garden layout design. Flower arrangements, paths, turf selections, and microclimate gardens.",
    "main_content": """
        <section class="page-hero" style="background-image: linear-gradient(to bottom, rgba(26, 59, 43, 0.6), rgba(28, 28, 26, 0.7)), url('assets/images/garden_design_1779252909196.png');">
            <div class="container fade-up">
                <span class="page-hero-subtitle">INDIVIDUAL SERVICE</span>
                <h1>Garden Design</h1>
                <p>Creating organic floral layouts, ornamental borders, and rich botanical experiences.</p>
            </div>
        </section>

        <section class="section">
            <div class="container split-layout">
                <div class="image-reveal fade-up">
                    <img src="assets/images/about_image_1779252433915.png" alt="Beautiful garden layout" style="width: 100%; height: 500px; border-radius: 8px;">
                </div>
                <div class="split-content fade-up">
                    <h2>Cultivating Living Tapestries</h2>
                    <p>Garden design is a careful balance of colors, heights, foliage textures, and seasonal cycles. A well-designed garden looks striking in the peak of summer, but remains architecturally interesting during winter snows and autumn decay.</p>
                    <p>We design specific floral templates. From structural, drought-tolerant modern grass arrays to lavish English classical borders filled with delphiniums, lavender, and structured white roses. We evaluate your soil pH levels, add specialized mycorrhizal fungi, and install subterranean slow-release watering rings.</p>
                    <p>Our horticulturists selectively choose specimen trees and plants from our private nursery to guarantee they are strong and acclimated to local conditions, avoiding transplant stress.</p>
                    <a href="get-quote.html" class="btn btn-primary" style="margin-top: 1.5rem;">Request Garden Proposal</a>
                </div>
            </div>
        </section>

        <section class="section bg-forest text-off-white">
            <div class="container">
                <div class="section-header text-center fade-up">
                    <span class="section-subtitle" style="color: var(--color-lime);">GARDEN VARIETIES</span>
                    <h2 style="color: var(--color-off-white);">Selected Garden Aesthetics</h2>
                </div>
                <div class="values-grid">
                    <div class="value-card fade-up">
                        <h3>Minimalist Structural</h3>
                        <p>Focuses on strong geometric angles. Reeds, ornamental grasses, agave accents, white gravel paths, and structural boxwood spheres.</p>
                    </div>
                    <div class="value-card fade-up">
                        <h3>Biophilic Woodlands</h3>
                        <p>Rich, shade-loving layers. Hostas, structural ferns, maples with soft leaves, mossy groundcovers, and bubbling natural rock pools.</p>
                    </div>
                    <div class="value-card fade-up">
                        <h3>Drought-Resistant Eco</h3>
                        <p>Sustainable botanical designs. Sage variants, lavender, olive trees, native wild meadows, and smart water retention basins.</p>
                    </div>
                </div>
            </div>
        </section>
    """
}

# 6. SERVICE SUBPAGE: VILLA LANDSCAPING
PAGES_CONTENT["villa-landscaping.html"] = {
    "title": "Villa & Estate Landscaping",
    "desc": "Elite villa landscaping, swimming pool decking integration, mood lighting, and privacy screening.",
    "main_content": """
        <section class="page-hero" style="background-image: linear-gradient(to bottom, rgba(26, 59, 43, 0.6), rgba(28, 28, 26, 0.7)), url('assets/images/villa_landscaping_premium.png');">
            <div class="container fade-up">
                <span class="page-hero-subtitle">INDIVIDUAL SERVICE</span>
                <h1>Villa & Estate Landscaping</h1>
                <p>Creating premium, private outdoor living environments for high-end residential estates.</p>
            </div>
        </section>

        <section class="section">
            <div class="container split-layout">
                <div class="split-content fade-up">
                    <h2>Private Sanctuary Design</h2>
                    <p>Luxury villas demand a landscape design that reflects the home's architecture. We approach villa landscaping as a way to create distinct, luxurious "outdoor rooms" that flow seamlessly from the main residence.</p>
                    <p>We specialize in integrating poolside decking, creating custom fire pit seating circles, and planting tall evergreen privacy screens (such as Columnar Cypress or Cherry Laurel hedges) to block outside viewlines without creating sterile walls.</p>
                    <p>We coordinate our installs with automated, low-voltage outdoor lighting grids. Using premium solid brass fixtures, we paint trees, pathways, and water fountains in warm, dimmable gold light, transforming the villa grounds into a stunning evening retreat.</p>
                    <a href="get-quote.html" class="btn btn-primary" style="margin-top: 1.5rem;">Request Villa Proposal</a>
                </div>
                <div class="image-reveal fade-up">
                    <img src="assets/images/service_1_1779252450083.png" alt="Luxury villa poolside lounge" style="width: 100%; height: 500px; border-radius: 8px;">
                </div>
            </div>
        </section>
    """
}

# 7. SERVICE SUBPAGE: COMMERCIAL LANDSCAPING
PAGES_CONTENT["commercial-landscaping.html"] = {
    "title": "Commercial Landscaping",
    "desc": "Modern corporate campus greening, green walls for office lobbies, and public plazas.",
    "main_content": """
        <section class="page-hero" style="background-image: linear-gradient(to bottom, rgba(26, 59, 43, 0.6), rgba(28, 28, 26, 0.7)), url('assets/images/commercial_biophilic_office.png');">
            <div class="container fade-up">
                <span class="page-hero-subtitle">INDIVIDUAL SERVICE</span>
                <h1>Commercial Landscaping</h1>
                <p>Eco-friendly biophilic designs, green lobbies, and cooling layouts for office centers.</p>
            </div>
        </section>

        <section class="section">
            <div class="container split-layout">
                <div class="image-reveal fade-up">
                    <img src="assets/images/commercial_landscape_1779252891896.png" alt="Corporate office landscaping" style="width: 100%; height: 500px; border-radius: 8px;">
                </div>
                <div class="split-content fade-up">
                    <h2>Biophilia in Corporate Design</h2>
                    <p>Modern workplaces are shifting from concrete towers to environments that support human health. Biophilic landscaping—adding live green vertical walls, outdoor employee garden lounges, and indoor trees—has been shown to lower employee fatigue and increase creative output.</p>
                    <p>Our commercial team works alongside general contractors to deliver green building certifications (such as LEED or WELL standards). We install smart, automated irrigation grids that connect to weather data, reducing water waste by up to 40%.</p>
                    <p>We ensure that all public planting selections are hardy, clear of pedestrian walkways, and designed for low-maintenance, keeping your business park looking crisp and clean year-round.</p>
                    <a href="get-quote.html" class="btn btn-primary" style="margin-top: 1.5rem;">Request Commercial Proposal</a>
                </div>
            </div>
        </section>
    """
}

# 8. SERVICE SUBPAGE: TERRACE GARDENS
PAGES_CONTENT["terrace-gardens.html"] = {
    "title": "Terrace Gardens & Rooftops",
    "desc": "Rooftop load structural planning, drainage layers, lightweight soil, windbreaks, and automated drip irrigation.",
    "main_content": """
        <section class="page-hero" style="background-image: linear-gradient(to bottom, rgba(26, 59, 43, 0.6), rgba(28, 28, 26, 0.7)), url('assets/images/terrace_garden_1779252927946.png');">
            <div class="container fade-up">
                <span class="page-hero-subtitle">INDIVIDUAL SERVICE</span>
                <h1>Terrace Gardens & Rooftops</h1>
                <p>Creating private, elevated sanctuaries high above the city skyline.</p>
            </div>
        </section>

        <section class="section">
            <div class="container split-layout">
                <div class="split-content fade-up">
                    <h2>Rooftop Botanical Engineering</h2>
                    <p>Building a garden on top of a skyscraper or penthouse requires serious technical engineering. At GREENWORLD, our structural team coordinates load capacity reviews to calculate exactly how much weight can be added to the roof structure.</p>
                    <p>We install modular waterproofing root barriers, high-flow drainage trays, and custom-mixed, lightweight volcanic grow mediums that retain water while staying half the weight of standard topsoils.</p>
                    <p>High-altitude plants face strong wind currents and intense sun. We choose specialized structural shrubs (like Olive standards, dwarf pines, and sturdy bamboo screens) and install custom-made planters to anchor them against the elements.</p>
                    <a href="get-quote.html" class="btn btn-primary" style="margin-top: 1.5rem;">Request Terrace Proposal</a>
                </div>
                <div class="image-reveal fade-up">
                    <img src="assets/images/terrace_garden_1779252927946.png" alt="Luxurious penthouse terrace" style="width: 100%; height: 500px; border-radius: 8px;">
                </div>
            </div>
        </section>
    """
}

# 9. SERVICE SUBPAGE: INDOOR PLANTS
PAGES_CONTENT["indoor-plants.html"] = {
    "title": "Indoor Plant Design",
    "desc": "Custom indoor plants, biophilic office layouts, vertical green walls, and indoor plant maintenance.",
    "main_content": """
        <section class="page-hero" style="background-image: linear-gradient(to bottom, rgba(26, 59, 43, 0.6), rgba(28, 28, 26, 0.7)), url('assets/images/indoor_plants_1779252871509.png');">
            <div class="container fade-up">
                <span class="page-hero-subtitle">INDIVIDUAL SERVICE</span>
                <h1>Indoor Plant Design</h1>
                <p>Bringing nature inside to support clean air, quiet spaces, and mental clarity.</p>
            </div>
        </section>

        <section class="section">
            <div class="container split-layout">
                <div class="image-reveal fade-up">
                    <img src="assets/images/indoor_plants_1779252871509.png" alt="Indoor botanical planter layout" style="width: 100%; height: 500px; border-radius: 8px;">
                </div>
                <div class="split-content fade-up">
                    <h2>Biophilic Interior Styling</h2>
                    <p>Indoor landscaping is more than putting a potted plant in a corner. We design layouts that consider light levels, air circulation, and interior design styles. Our custom-designed green walls utilize modular panels with built-in irrigation, creating clean, green murals.</p>
                    <p>We source structural indoor plants, such as Variegated Monsteras, Ficus Lyrata standard trees, and healthy Kentia Palms, placing them in handcrafted clay pots that match your color palette.</p>
                    <p>Our services include weekly indoor plant maintenance, where our technicians trim, clean, dust leaves, test soil moisture, and check for pests, keeping your indoor garden green and healthy.</p>
                    <a href="get-quote.html" class="btn btn-primary" style="margin-top: 1.5rem;">Request Indoor Design Proposal</a>
                </div>
            </div>
        </section>
    """
}

# 10. SERVICE SUBPAGE: OUTDOOR PLANTS
PAGES_CONTENT["outdoor-plants.html"] = {
    "title": "Outdoor Plants & Specimen Trees",
    "desc": "Acclimatized outdoor trees, ornamental shrubs, drought-resistant gardens, and local plants.",
    "main_content": """
        <section class="page-hero" style="background-image: linear-gradient(to bottom, rgba(26, 59, 43, 0.6), rgba(28, 28, 26, 0.7)), url('assets/images/garden_design_1779252909196.png');">
            <div class="container fade-up">
                <span class="page-hero-subtitle">INDIVIDUAL SERVICE</span>
                <h1>Outdoor Plants & Specimen Trees</h1>
                <p>Curated collections of matured trees, decorative shrubs, and native grasses.</p>
            </div>
        </section>

        <section class="section">
            <div class="container split-layout">
                <div class="split-content fade-up">
                    <h2>Selecting Resilient Flora</h2>
                    <p>A beautiful landscape design relies on choosing the right plants for the location. We avoid generic nursery plants, choosing instead custom-propagated native species and specimen trees that grow naturally in local soil and weather conditions.</p>
                    <p>Our plants are grown to be strong, meaning they require less fertilizer, handle droughts better, and resist common garden pests, saving water and maintenance costs.</p>
                    <p>Whether you need mature Olive trees for Mediterranean villas, Japanese Maples for shady courtyards, or drought-tolerant fescues, our plant experts deliver and install them using premium organic compost to ensure a healthy start.</p>
                    <a href="get-quote.html" class="btn btn-primary" style="margin-top: 1.5rem;">Inquire About Plant Selection</a>
                </div>
                <div class="image-reveal fade-up">
                    <img src="assets/images/about_image_1779252433915.png" alt="Lush evergreen plants" style="width: 100%; height: 500px; border-radius: 8px;">
                </div>
            </div>
        </section>
    """
}

# 11. SERVICE SUBPAGE: NURSERY
PAGES_CONTENT["nursery.html"] = {
    "title": "Our Nursery & Cultivation Center",
    "desc": "Visit GREENWORLD's 50-acre private nursery. Rare exotic plants, botanical greenhouses, and specimen trees.",
    "main_content": """
        <section class="page-hero" style="background-image: linear-gradient(to bottom, rgba(26, 59, 43, 0.6), rgba(28, 28, 26, 0.7)), url('assets/images/nursery_greenhouse_luxury.png');">
            <div class="container fade-up">
                <span class="page-hero-subtitle">THE SOURCE</span>
                <h1>Our Nursery & Cultivation Center</h1>
                <p>Propagating the rare, the structural, and the resilient botanical specimens.</p>
            </div>
        </section>

        <section class="section">
            <div class="container split-layout">
                <div class="image-reveal fade-up">
                    <img src="assets/images/nursery_greenhouse_luxury.png" alt="Inside botanical greenhouse" style="width: 100%; height: 500px; border-radius: 8px;">
                </div>
                <div class="split-content fade-up">
                    <h2>Our 50-Acre Growing Grounds</h2>
                    <p>To maintain absolute quality control over our designs, GREENWORLD operates a private, state-of-the-art 50-acre nursery facility. Here, we propagate rare, exotic, and structural plants from seed and cutting under clean, monitored conditions.</p>
                    <p>Our nursery serves as an acclimatization zone. Plants brought from other climates spend several months adjusting in our shade houses and greenhouses, ensuring they are strong and ready for local weather conditions before they are moved to client estates.</p>
                    <p>Private clients and architects are welcome to book guided walkthroughs of our greenhouses, choosing the exact specimen trees, palms, and structural shrubs they want for their upcoming designs.</p>
                    <a href="book-consultation.html" class="btn btn-primary" style="margin-top: 1.5rem;">Schedule Nursery Visit</a>
                </div>
            </div>
        </section>
    """
}

# 12. SERVICE SUBPAGE: PLANT STORE
PAGES_CONTENT["plant-store.html"] = {
    "title": "The Plant Store",
    "desc": "Shop curated specimen plants, custom soil mixes, minimalist clay pots, and high-end gardening accessories.",
    "main_content": """
        <section class="page-hero" style="background-image: linear-gradient(to bottom, rgba(26, 59, 43, 0.6), rgba(28, 28, 26, 0.7)), url('assets/images/indoor_plants_1779252871509.png');">
            <div class="container fade-up">
                <span class="page-hero-subtitle">CURATED BOUTIQUE</span>
                <h1>The Plant Store</h1>
                <p>Exclusive botanical specimens and high-end modern terracotta vessels.</p>
            </div>
        </section>

        <!-- Plant catalog list -->
        <section class="section">
            <div class="container">
                <div class="section-header split-layout fade-up">
                    <div>
                        <h2>Curated Specimens</h2>
                        <p>Hand-chosen plant species and pots delivered directly to your doorstep.</p>
                    </div>
                    <div class="store-filter">
                        <button class="store-filter-btn active">All Items</button>
                        <button class="store-filter-btn">Indoor Plants</button>
                        <button class="store-filter-btn">planters</button>
                    </div>
                </div>
                <div class="store-grid">
                    <div class="store-item fade-up">
                        <img src="assets/images/indoor_plants_1779252871509.png" alt="Monstera Variegata">
                        <div class="store-item-info">
                            <span>INDOOR PLANT</span>
                            <h3>Monstera Deliciosa Variegata</h3>
                            <span class="price">$85.00</span>
                            <button class="btn btn-primary btn-add-cart" onclick="alert('Added Monstera Variegata to cart!')">Add to Cart</button>
                        </div>
                    </div>
                    <div class="store-item fade-up">
                        <img src="assets/images/about_image_1779252433915.png" alt="Ficus Lyrata standard">
                        <div class="store-item-info">
                            <span>INDOOR PLANT</span>
                            <h3>Ficus Lyrata Standard</h3>
                            <span class="price">$120.00</span>
                            <button class="btn btn-primary btn-add-cart" onclick="alert('Added Ficus Lyrata to cart!')">Add to Cart</button>
                        </div>
                    </div>
                    <div class="store-item fade-up">
                        <img src="assets/images/service_2_1779252466400.png" alt="Minimalist Terracotta pot">
                        <div class="store-item-info">
                            <span>PLANTER</span>
                            <h3>Minimalist Terracotta Pot</h3>
                            <span class="price">$45.00</span>
                            <button class="btn btn-primary btn-add-cart" onclick="alert('Added Terracotta Pot to cart!')">Add to Cart</button>
                        </div>
                    </div>
                    <div class="store-item fade-up">
                        <img src="assets/images/garden_design_1779252909196.png" alt="Bonsai Juniper">
                        <div class="store-item-info">
                            <span>COLLECTOR</span>
                            <h3>Japanese Bonsai Juniper</h3>
                            <span class="price">$250.00</span>
                            <button class="btn btn-primary btn-add-cart" onclick="alert('Added Bonsai Juniper to cart!')">Add to Cart</button>
                        </div>
                    </div>
                </div>
            </div>
        </section>
    """
}

# 13. SERVICE SUBPAGE: MAINTENANCE
PAGES_CONTENT["maintenance-services.html"] = {
    "title": "Meticulous Care & Maintenance",
    "desc": "Elite estate gardening care, weekly pruning, fertilization adjustments, and irrigation monitoring.",
    "main_content": """
        <section class="page-hero" style="background-image: linear-gradient(to bottom, rgba(26, 59, 43, 0.6), rgba(28, 28, 26, 0.7)), url('assets/images/commercial_landscape_1779252891896.png');">
            <div class="container fade-up">
                <span class="page-hero-subtitle">INDIVIDUAL SERVICE</span>
                <h1>Meticulous Care & Maintenance</h1>
                <p>Nurturing and preserving high-end residential and commercial botanical designs.</p>
            </div>
        </section>

        <section class="section">
            <div class="container split-layout">
                <div class="split-content fade-up">
                    <h2>Protecting Your Botanical Investment</h2>
                    <p>Creating a beautiful landscape design is only the first step. To ensure plants look stunning year after year, they require consistent, professional care. Our maintenance team provides white-glove landscape care services, ensuring your estate looks pristine without disrupting your routine.</p>
                    <p>Our routine checkups cover more than just mowing lawns and trimming branches. Our certified technicians test soil pH levels, add custom organic nutrients, prune plants to encourage healthy growth, check automated watering systems, and address potential plant issues early.</p>
                    <p>We structure custom weekly, monthly, and seasonal maintenance packages tailored to the specific needs of your garden's plant species, soil blends, and layout design.</p>
                    <a href="get-quote.html" class="btn btn-primary" style="margin-top: 1.5rem;">Request Maintenance Proposal</a>
                </div>
                <div class="image-reveal fade-up">
                    <img src="assets/images/commercial_landscape_1779252891896.png" alt="Worker trimming bushes" style="width: 100%; height: 500px; border-radius: 8px;">
                </div>
            </div>
        </section>
    """
}

# 14. PROJECT SHOWCASE (using showcase.html to match navigation links)
PAGES_CONTENT["showcase.html"] = {
    "title": "Project Showcase",
    "desc": "Browse our portfolio of award-winning landscape design projects, luxury residential estate gardens, and biophilic corporate offices.",
    "main_content": """
        <section class="page-hero" style="background-image: linear-gradient(to bottom, rgba(26, 59, 43, 0.6), rgba(28, 28, 26, 0.7)), url('assets/images/hero_landscape_1779252854233.png');">
            <div class="container fade-up">
                <span class="page-hero-subtitle">OUR WORKS</span>
                <h1>Landscape Architecture Showcase</h1>
                <p>Explore how we bring premium landscaping and modern architectural harmony to life.</p>
            </div>
        </section>

        <!-- Showcase grid with filters -->
        <section class="section">
            <div class="container">
                <div class="section-header split-layout fade-up">
                    <div>
                        <h2>Selected Landscapes</h2>
                        <p>Filtering recent landscape creations by scale and design layout.</p>
                    </div>
                    <div class="store-filter">
                        <button class="store-filter-btn active">All Projects</button>
                        <button class="store-filter-btn">Residential</button>
                        <button class="store-filter-btn">Commercial</button>
                        <button class="store-filter-btn">Rooftops</button>
                    </div>
                </div>
                
                <div class="showcase-list-grid">
                    <!-- Project 1 -->
                    <div class="showcase-item-card fade-up">
                        <img src="assets/images/villa_landscaping_premium.png" alt="Oakridge estate villa">
                        <div class="showcase-item-info">
                            <span class="showcase-tag">VILLA LANDSCAPING | BEVERLY HILLS</span>
                            <h3>The Oakridge Estate</h3>
                            <p>A minimalist estate landscape featuring local limestone walkways, geometric hedges, water features, and custom twilight lighting.</p>
                            <a href="case-studies.html" class="read-more">Read Case Study</a>
                        </div>
                    </div>
                    <!-- Project 2 -->
                    <div class="showcase-item-card fade-up">
                        <img src="assets/images/commercial_biophilic_office.png" alt="Corporate office lobby vertical greenwall">
                        <div class="showcase-item-info">
                            <span class="showcase-tag">COMMERCIAL PLAZA | SEATTLE</span>
                            <h3>Biophilic Corporate Plaza</h3>
                            <p>A multi-floor indoor living green wall combined with exterior shade gardens to filter air and naturally cool the glass entrance.</p>
                            <a href="case-studies.html" class="read-more">Read Case Study</a>
                        </div>
                    </div>
                    <!-- Project 3 -->
                    <div class="showcase-item-card fade-up">
                        <img src="assets/images/terrace_garden_1779252927946.png" alt="Penthouse roof terrace garden overlooking city">
                        <div class="showcase-item-info">
                            <span class="showcase-tag">TERRACE GARDEN | SAN FRANCISCO</span>
                            <h3>The Skyline Penthouse</h3>
                            <p>Lightweight planters, subterranean drip lines, structural windbreaks, and drought-resistant flora designed for a coastal rooftop.</p>
                            <a href="case-studies.html" class="read-more">Read Case Study</a>
                        </div>
                    </div>
                </div>
            </div>
        </section>
    """
}

# Duplicate project-showcase.html to avoid 404s
PAGES_CONTENT["project-showcase.html"] = PAGES_CONTENT["showcase.html"]

# 15. GALLERY
PAGES_CONTENT["gallery.html"] = {
    "title": "Visual Gallery",
    "desc": "A visual collection of our finest landscaping designs, lush garden layouts, luxury poolsides, and plant arrangements.",
    "main_content": """
        <section class="page-hero" style="background-image: linear-gradient(to bottom, rgba(26, 59, 43, 0.6), rgba(28, 28, 26, 0.7)), url('assets/images/terrace_garden_1779252927946.png');">
            <div class="container fade-up">
                <span class="page-hero-subtitle">VISUAL IMMERSION</span>
                <h1>Visual Media Gallery</h1>
                <p>A closer look at the textures, plants, and structural layouts we create.</p>
            </div>
        </section>

        <!-- Media grid with lightbox trigger -->
        <section class="section">
            <div class="container">
                <div class="gallery-grid">
                    <div class="gallery-item fade-up" onclick="openLightbox(this)">
                        <img src="assets/images/hero_landscape_1779252854233.png" alt="Luxury entrance lawn with trees">
                        <div class="gallery-hover-overlay"><span>Enlarge</span></div>
                    </div>
                    <div class="gallery-item fade-up" onclick="openLightbox(this)">
                        <img src="assets/images/garden_design_1779252909196.png" alt="Shady pathway with flowers">
                        <div class="gallery-hover-overlay"><span>Enlarge</span></div>
                    </div>
                    <div class="gallery-item fade-up" onclick="openLightbox(this)">
                        <img src="assets/images/indoor_plants_1779252871509.png" alt="Elegant potted plants interior">
                        <div class="gallery-hover-overlay"><span>Enlarge</span></div>
                    </div>
                    <div class="gallery-item fade-up" onclick="openLightbox(this)">
                        <img src="assets/images/terrace_garden_1779252927946.png" alt="Penthouse roof tiles and grass">
                        <div class="gallery-hover-overlay"><span>Enlarge</span></div>
                    </div>
                    <div class="gallery-item fade-up" onclick="openLightbox(this)">
                        <img src="assets/images/about_image_1779252433915.png" alt="Acclimatized outdoor hedges">
                        <div class="gallery-hover-overlay"><span>Enlarge</span></div>
                    </div>
                    <div class="gallery-item fade-up" onclick="openLightbox(this)">
                        <img src="assets/images/commercial_landscape_1779252891896.png" alt="Meticulous lawn stripes design">
                        <div class="gallery-hover-overlay"><span>Enlarge</span></div>
                    </div>
                </div>
            </div>
        </section>

        <!-- Lightbox modal container -->
        <div id="lightbox" class="lightbox" onclick="closeLightbox()">
            <span class="lightbox-close">&times;</span>
            <img id="lightbox-img" class="lightbox-content" src="" alt="">
            <div id="lightbox-caption" class="lightbox-caption"></div>
        </div>
    """
}

# 16. CASE STUDIES
PAGES_CONTENT["case-studies.html"] = {
    "title": "Case Studies",
    "desc": "Detailed studies explaining client requirements, topographical challenges, botanical design solutions, and ecosystem impacts.",
    "main_content": """
        <section class="page-hero" style="background-image: linear-gradient(to bottom, rgba(26, 59, 43, 0.6), rgba(28, 28, 26, 0.7)), url('assets/images/commercial_landscape_1779252891896.png');">
            <div class="container fade-up">
                <span class="page-hero-subtitle">DETAILED CASE ARCHIVES</span>
                <h1>Case Studies & Design Notes</h1>
                <p>A closer look at how we analyze terrain, plan planting arrangements, and build sustainable landscapes.</p>
            </div>
        </section>

        <section class="section">
            <div class="container">
                
                <!-- Case study item 1 -->
                <div class="case-study-item fade-up">
                    <div class="split-layout">
                        <div>
                            <span class="section-subtitle">PROJECT CASE 01</span>
                            <h2>Oakridge Estate Landscaping</h2>
                            <div class="case-meta">
                                <div><strong>Client:</strong> Residential Private Estate</div>
                                <div><strong>Location:</strong> Beverly Hills, CA</div>
                                <div><strong>Scope:</strong> Landscape Design, Villa Gardens</div>
                            </div>
                            <div class="case-text">
                                <h3>The Challenge</h3>
                                <p>The property had a steep 20-degree sandy slope prone to soil erosion. The homeowner wanted a clean, modern layout that integrated with their concrete villa while ensuring strong hill stability.</p>
                                <h3>Our Botanical Solution</h3>
                                <p>We terraced the hill using native limestone retaining blocks and installed subsoil erosion mats. We planted deep-rooting native shrubs (like dwarf oaks and creeping rosemary) along with ornamental grasses to secure the slope naturally, avoiding heavy concrete walls.</p>
                                <h3>The Result</h3>
                                <p>The slope was completely stabilized, and soil erosion was reduced to zero. The client gained a beautiful terraced garden that features colorful wild lavender beds and paths, reflecting the modern villa architecture.</p>
                            </div>
                        </div>
                        <div>
                            <img src="assets/images/villa_landscaping_premium.png" alt="Oakridge finished estate layout" style="width: 100%; height: 500px; border-radius: 8px;">
                        </div>
                    </div>
                </div>

                <!-- Case study item 2 -->
                <div class="case-study-item fade-up" style="margin-top: 8rem; padding-top: 8rem; border-top: 1px solid var(--color-beige);">
                    <div class="split-layout">
                        <div>
                            <img src="assets/images/terrace_garden_1779252927946.png" alt="Penthouse terrace after design" style="width: 100%; height: 500px; border-radius: 8px;">
                        </div>
                        <div>
                            <span class="section-subtitle">PROJECT CASE 02</span>
                            <h2>The Penthouse Skyline Garden</h2>
                            <div class="case-meta">
                                <div><strong>Client:</strong> Penthouse Owner</div>
                                <div><strong>Location:</strong> San Francisco, CA</div>
                                <div><strong>Scope:</strong> Terrace Gardening, Rooftop Engineering</div>
                            </div>
                            <div class="case-text">
                                <h3>The Challenge</h3>
                                <p>A penthouse terrace facing strong coastal winds and strict roof weight restrictions. Standard soil matrices and wind patterns prevented standard plant species from growing successfully.</p>
                                <h3>Our Botanical Solution</h3>
                                <p>We installed custom modular planters made from lightweight powder-coated aluminum, anchoring them to structural columns. We mixed a lightweight soil compound using pumice and coconut coir, and planted wind-resilient olives and ornamental grasses to create a natural windbreak.</p>
                                <h3>The Result</h3>
                                <p>We created a private, wind-sheltered terrace garden that functions as an outdoor lounge, adding visual appeal while staying within structural weight limits.</p>
                            </div>
                        </div>
                    </div>
                </div>

            </div>
        </section>
    """
}

# 17. TESTIMONIALS
PAGES_CONTENT["testimonials.html"] = {
    "title": "Client Testimonials",
    "desc": "Read feedback and letters from estate owners, facility directors, and commercial developers who choose GREENWORLD.",
    "main_content": """
        <section class="page-hero" style="background-image: linear-gradient(to bottom, rgba(26, 59, 43, 0.6), rgba(28, 28, 26, 0.7)), url('assets/images/garden_design_1779252909196.png');">
            <div class="container fade-up">
                <span class="page-hero-subtitle">CLIENT JOURNAL</span>
                <h1>Testimonials & Feedback</h1>
                <p>Read opinions and letters from commercial facility directors and luxury estate owners.</p>
            </div>
        </section>

        <section class="section">
            <div class="container">
                <div class="testimonials-grid">
                    <div class="testimonial-card-full fade-up">
                        <p class="testimonial-quote">"GREENWORLD's team demonstrated absolute professionalism. They designed and built our office lobby green walls on time, coordinating with our general contractor. The integrated drip system runs clean with zero leaks."</p>
                        <div class="testimonial-user">
                            <strong>Arthur Pendelton</strong>
                            <span>Facilities Director, Nexus Tech Plaza</span>
                        </div>
                    </div>
                    <div class="testimonial-card-full fade-up">
                        <p class="testimonial-quote">"We are very happy with our garden design. The plants chosen by Clara Thorne survive the intense summer sun, and the low-voltage lights look stunning at night. Highly recommended."</p>
                        <div class="testimonial-user">
                            <strong>Sarah & David K.</strong>
                            <span>Bel Air Villa Owners</span>
                        </div>
                    </div>
                    <div class="testimonial-card-full fade-up">
                        <p class="testimonial-quote">"Rooftop landscape engineering is difficult, but Julian Grey handled the weight limits and windbreaks perfectly. The garden provides a private sanctuary high above the city."</p>
                        <div class="testimonial-user">
                            <strong>Lady Evelyn Sterling</strong>
                            <span>Penthouse Owner, Skyline Tower</span>
                        </div>
                    </div>
                </div>
            </div>
        </section>
    """
}

# 18. BLOG
PAGES_CONTENT["blog.html"] = {
    "title": "Green Journal & Blog",
    "desc": "Read gardening design trends, indoor plant placement tips, irrigation ideas, and horticultural updates from our botanists.",
    "main_content": """
        <section class="page-hero" style="background-image: linear-gradient(to bottom, rgba(26, 59, 43, 0.6), rgba(28, 28, 26, 0.7)), url('assets/images/garden_design_1779252909196.png');">
            <div class="container fade-up">
                <span class="page-hero-subtitle">GREEN JOURNAL</span>
                <h1>Our Blog & Botanical Journal</h1>
                <p>Sharing horticultural tips, landscape ideas, and green design trends.</p>
            </div>
        </section>

        <section class="section">
            <div class="container">
                <div class="blog-grid" style="grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));">
                    <div class="blog-card fade-up">
                        <img src="assets/images/indoor_plants_1779252871509.png" alt="Variegated Monstera leaves">
                        <div class="blog-card-content">
                            <span class="blog-date">May 18, 2026</span>
                            <h3>Biophilic Design in Modern Workspaces</h3>
                            <p>How adding structural plants and modular green walls can improve office air quality and support employee productivity.</p>
                            <a href="#" class="read-more">Read Full Post</a>
                        </div>
                    </div>
                    <div class="blog-card fade-up">
                        <img src="assets/images/terrace_garden_1779252927946.png" alt="Terrace planters line">
                        <div class="blog-card-content">
                            <span class="blog-date">May 12, 2026</span>
                            <h3>Rooftop Wind and Soil Engineering</h3>
                            <p>An overview of lightweight volcanic soil matrices and windbreak structures designed for penthouses and urban roofs.</p>
                            <a href="#" class="read-more">Read Full Post</a>
                        </div>
                    </div>
                    <div class="blog-card fade-up">
                        <img src="assets/images/garden_design_1779252909196.png" alt="Slate pathway with gravel">
                        <div class="blog-card-content">
                            <span class="blog-date">May 05, 2026</span>
                            <h3>Acoustic Water Walls in Small Courtyards</h3>
                            <p>Using running water walls and slate basins to mask ambient city noises and create peaceful urban garden spaces.</p>
                            <a href="#" class="read-more">Read Full Post</a>
                        </div>
                    </div>
                </div>
            </div>
        </section>
    """
}

# 19. FAQ
PAGES_CONTENT["faq.html"] = {
    "title": "FAQ",
    "desc": "Frequently asked questions regarding premium landscaping, project costs, planting timelines, and monthly garden care programs.",
    "main_content": """
        <section class="page-hero" style="background-image: linear-gradient(to bottom, rgba(26, 59, 43, 0.6), rgba(28, 28, 26, 0.7)), url('assets/images/indoor_plants_1779252871509.png');">
            <div class="container fade-up">
                <span class="page-hero-subtitle">CLIENT ASSISTANCE</span>
                <h1>Frequently Asked Questions</h1>
                <p>Answers to common questions regarding design planning, plant selection, and installation timelines.</p>
            </div>
        </section>

        <!-- FAQ Accordion -->
        <section class="section">
            <div class="container" style="max-width: 900px;">
                <div class="faq-accordion">
                    <div class="faq-item fade-up">
                        <div class="faq-question" onclick="toggleFaq(this)">
                            <h3>What is the typical timeline for a luxury villa landscape design?</h3>
                            <span class="faq-icon">+</span>
                        </div>
                        <div class="faq-answer">
                            <p>Our typical landscape process takes 6 to 12 weeks. This includes the initial site survey, soil tests, creating 3D rendering designs, choosing plant selections, and planning the hardscape structures. Large commercial parks or expansive residential estates may require more time.</p>
                        </div>
                    </div>

                    <div class="faq-item fade-up">
                        <div class="faq-question" onclick="toggleFaq(this)">
                            <h3>How do you handle roof weight limitations for terrace gardens?</h3>
                            <span class="faq-icon">+</span>
                        </div>
                        <div class="faq-answer">
                            <p>We work closely with structural engineers to review weight limits before starting any rooftop garden design. We use lightweight planters made from aluminum or fiberglass, install high-flow drainage grids, and use customized growing mediums instead of heavy topsoils.</p>
                        </div>
                    </div>

                    <div class="faq-item fade-up">
                        <div class="faq-question" onclick="toggleFaq(this)">
                            <h3>Do you provide ongoing care and maintenance?</h3>
                            <span class="faq-icon">+</span>
                        </div>
                        <div class="faq-answer">
                            <p>Yes. We offer ongoing maintenance and care programs for all our landscape designs. Our horticulturists visit weekly or monthly to test soil nutrition levels, prune plantings, audit automated irrigation timers, and keep the garden healthy year-round.</p>
                        </div>
                    </div>

                    <div class="faq-item fade-up">
                        <div class="faq-question" onclick="toggleFaq(this)">
                            <h3>Can you incorporate native drought-resistant plants?</h3>
                            <span class="faq-icon">+</span>
                        </div>
                        <div class="faq-answer">
                            <p>Absolutely. We prioritize native, drought-resistant plant selections in our designs. Choosing plants that grow naturally in local soil and weather patterns helps conserve water and keeps the landscape resilient through seasonal changes.</p>
                        </div>
                    </div>
                </div>
            </div>
        </section>
    """
}

# 20. CAREERS
PAGES_CONTENT["careers.html"] = {
    "title": "Careers",
    "desc": "Join GREENWORLD's elite team of landscape architects, master horticulturists, and biophilic system designers.",
    "main_content": """
        <section class="page-hero" style="background-image: linear-gradient(to bottom, rgba(26, 59, 43, 0.6), rgba(28, 28, 26, 0.7)), url('assets/images/commercial_landscape_1779252891896.png');">
            <div class="container fade-up">
                <span class="page-hero-subtitle">GROW WITH US</span>
                <h1>Careers in Green Architecture</h1>
                <p>Join our team of landscape designers, botanists, and environmental installation specialists.</p>
            </div>
        </section>

        <!-- Careers details -->
        <section class="section">
            <div class="container">
                <div class="section-header text-center fade-up">
                    <span class="section-subtitle">OUR ENVIRONMENT</span>
                    <h2>Why Work at GREENWORLD?</h2>
                    <p style="margin: 0 auto;">We offer competitive compensation, continuing botanical training, and the opportunity to design luxury projects.</p>
                </div>
                
                <div class="careers-openings-grid">
                    <div class="career-role-card fade-up">
                        <span class="role-location">BEVERLY HILLS, CA | FULL-TIME</span>
                        <h3>Senior Landscape Designer</h3>
                        <p>We are seeking a senior designer with 5+ years of experience in luxury residential landscaping. Must be proficient in CAD, 3D rendering tools, and local plant selections.</p>
                        <button class="btn btn-primary" onclick="alert('Thank you for your interest! Please send your portfolio to careers@greenworld.design')">Apply Now</button>
                    </div>
                    <div class="career-role-card fade-up">
                        <span class="role-location">NURSERY FARMS, CA | FULL-TIME</span>
                        <h3>Master Horticulturist</h3>
                        <p>Responsible for managing propagation greenhouses, monitoring soil nutrition, conducting plant health audits, and assisting design teams with plant selections.</p>
                        <button class="btn btn-primary" onclick="alert('Thank you for your interest! Please send your portfolio to careers@greenworld.design')">Apply Now</button>
                    </div>
                </div>
            </div>
        </section>
    """
}

# 21. CONTACT
PAGES_CONTENT["contact.html"] = {
    "title": "Contact Us",
    "desc": "Get in touch with GREENWORLD. Phone number, email address, corporate location, and project inquiry form.",
    "main_content": """
        <section class="page-hero" style="background-image: linear-gradient(to bottom, rgba(26, 59, 43, 0.6), rgba(28, 28, 26, 0.7)), url('assets/images/terrace_garden_1779252927946.png');">
            <div class="container fade-up">
                <span class="page-hero-subtitle">GET IN TOUCH</span>
                <h1>Contact Our Design Team</h1>
                <p>Reach out to discuss your upcoming residential or commercial landscape project.</p>
            </div>
        </section>

        <!-- Contact Form and details split -->
        <section class="section">
            <div class="container contact-grid">
                
                <div class="contact-info fade-up">
                    <h2>Ready to Elevate Your Space?</h2>
                    <p>Contact our design team to schedule a site analysis and discuss how we can bring your landscape vision to life.</p>
                    
                    <div class="info-block">
                        <h4>Contact Details</h4>
                        <p>greenworldlandscaping.hyd@gmail.com<br>8499983998</p>
                    </div>

                    <div class="info-block">
                        <h4>Office Hours</h4>
                        <p>Sunday &ndash; Friday: 6:00 AM &ndash; 10:00 PM</p>
                    </div>
                </div>

                <div class="contact-form-wrapper fade-up">
                    <form class="contact-form" onsubmit="event.preventDefault(); alert('Thank you for your message! Our design team will contact you within 24 hours.');">
                        <div class="form-group">
                            <label for="name">Full Name</label>
                            <input type="text" id="name" required placeholder="John Doe">
                        </div>
                        <div class="form-group">
                            <label for="email">Email Address</label>
                            <input type="email" id="email" required placeholder="john@example.com">
                        </div>
                        <div class="form-group">
                            <label for="service">Select Service</label>
                            <select id="service">
                                <option>Landscape Design</option>
                                <option>Villa Landscaping</option>
                                <option>Terrace Garden</option>
                                <option>Commercial Landscape</option>
                                <option>Indoor Plants</option>
                                <option>Nursery Consultation</option>
                                <option>Regular Maintenance</option>
                            </select>
                        </div>
                        <div class="form-group">
                            <label for="message">Project Description</label>
                            <textarea id="message" rows="5" required placeholder="Provide details about your property size, requirements, and design preferences..."></textarea>
                        </div>
                        <button type="submit" class="btn btn-primary" style="width: 100%;">Send Inquiry</button>
                    </form>
                </div>

            </div>
        </section>
    """
}

# 22. BOOK CONSULTATION
PAGES_CONTENT["book-consultation.html"] = {
    "title": "Book Consultation",
    "desc": "Schedule a private site analysis and consultation with our senior landscape architects.",
    "main_content": """
        <section class="page-hero" style="background-image: linear-gradient(to bottom, rgba(26, 59, 43, 0.6), rgba(28, 28, 26, 0.7)), url('assets/images/terrace_garden_1779252927946.png');">
            <div class="container fade-up">
                <span class="page-hero-subtitle">PLANNING SERVICES</span>
                <h1>Book a Consultation</h1>
                <p>Schedule a site analysis or virtual consultation with our landscape architects.</p>
            </div>
        </section>

        <!-- Calendar and scheduler -->
        <section class="section">
            <div class="container contact-grid">
                <div class="contact-info fade-up">
                    <h2>Site Analysis & Consultation</h2>
                    <p>During the consultation, our architect will analyze your site's solar angles, soil structure, drainage patterns, and review plant styles that align with your architecture.</p>
                    <div class="info-block">
                        <h4>Virtual Consultation</h4>
                        <p>A 45-minute video call to discuss initial design ideas and budget estimates. (Complementary)</p>
                    </div>
                    <div class="info-block">
                        <h4>In-Person Site Analysis</h4>
                        <p>A full on-site evaluation of topography, soil composition, and solar exposures. (Fee applies, credited toward project design)</p>
                    </div>
                </div>

                <div class="contact-form-wrapper fade-up">
                    <form class="contact-form" onsubmit="event.preventDefault(); alert('Consultation requested! Our team will contact you to confirm the time slot.');">
                        <div class="form-group">
                            <label>Consultation Type</label>
                            <select id="consultation-type">
                                <option>Virtual Design Call (45 Min)</option>
                                <option>On-Site Topography Survey</option>
                                <option>Nursery Walkthrough</option>
                            </select>
                        </div>
                        <div class="form-group">
                            <label for="date">Select Date</label>
                            <input type="date" id="date" required>
                        </div>
                        <div class="form-group">
                            <label for="time">Select Time Slot</label>
                            <select id="time">
                                <option>Morning (9:00 AM - 12:00 PM)</option>
                                <option>Afternoon (12:00 PM - 3:00 PM)</option>
                                <option>Late Afternoon (3:00 PM - 5:00 PM)</option>
                            </select>
                        </div>
                        <button type="submit" class="btn btn-primary" style="width: 100%;">Request Booking</button>
                    </form>
                </div>
            </div>
        </section>
    """
}

# 23. GET QUOTE
PAGES_CONTENT["get-quote.html"] = {
    "title": "Get Quote",
    "desc": "Request a customized landscaping installation quote. Interactive multi-step project cost estimation form.",
    "main_content": """
        <section class="page-hero" style="background-image: linear-gradient(to bottom, rgba(26, 59, 43, 0.6), rgba(28, 28, 26, 0.7)), url('assets/images/hero_landscape_1779252854233.png');">
            <div class="container fade-up">
                <span class="page-hero-subtitle">PROJECT PLANNING</span>
                <h1>Get a Project Quote</h1>
                <p>Complete our multi-step planner to request a customized design and installation estimate.</p>
            </div>
        </section>

        <!-- Multi-step Form -->
        <section class="section">
            <div class="container" style="max-width: 800px;">
                <div class="contact-form-wrapper">
                    <form class="contact-form" id="quote-multistep" onsubmit="event.preventDefault(); alert('Thank you! Your project details have been received and our design team will prepare your estimate.');">
                        
                        <!-- Step 1: Project Scope -->
                        <div class="quote-step active" id="step-1">
                            <h3 style="margin-bottom: 1.5rem; color: var(--color-forest);">Step 1: Project Type</h3>
                            <div class="form-group">
                                <label>What services do you require?</label>
                                <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; margin-top: 1rem;">
                                    <label style="border: 1px solid var(--color-beige); padding: 1rem; border-radius: 4px; cursor: pointer; display: flex; align-items: center; gap: 0.5rem;">
                                        <input type="checkbox" name="scope" value="villa"> Villa Landscaping
                                    </label>
                                    <label style="border: 1px solid var(--color-beige); padding: 1rem; border-radius: 4px; cursor: pointer; display: flex; align-items: center; gap: 0.5rem;">
                                        <input type="checkbox" name="scope" value="terrace"> Terrace Garden
                                    </label>
                                    <label style="border: 1px solid var(--color-beige); padding: 1rem; border-radius: 4px; cursor: pointer; display: flex; align-items: center; gap: 0.5rem;">
                                        <input type="checkbox" name="scope" value="commercial"> Commercial Plaza
                                    </label>
                                    <label style="border: 1px solid var(--color-beige); padding: 1rem; border-radius: 4px; cursor: pointer; display: flex; align-items: center; gap: 0.5rem;">
                                        <input type="checkbox" name="scope" value="maintenance"> Regular Care
                                    </label>
                                </div>
                            </div>
                            <button type="button" class="btn btn-primary" style="margin-top: 2rem;" onclick="nextStep(2)">Next Step →</button>
                        </div>

                        <!-- Step 2: Site & Budget -->
                        <div class="quote-step" id="step-2" style="display:none;">
                            <h3 style="margin-bottom: 1.5rem; color: var(--color-forest);">Step 2: Budget & Size</h3>
                            <div class="form-group">
                                <label for="site-size">Estimated Site Size (Sq Ft)</label>
                                <input type="number" id="site-size" placeholder="e.g. 5000">
                            </div>
                            <div class="form-group">
                                <label for="budget">Estimated Budget Range</label>
                                <select id="budget">
                                    <option>$10,000 - $50,000</option>
                                    <option>$50,000 - $150,000</option>
                                    <option>$150,000 - $500,000</option>
                                    <option>$500,000+</option>
                                </select>
                            </div>
                            <div style="display: flex; gap: 1rem; margin-top: 2rem;">
                                <button type="button" class="btn btn-outline" onclick="nextStep(1)">← Back</button>
                                <button type="button" class="btn btn-primary" onclick="nextStep(3)">Next Step →</button>
                            </div>
                        </div>

                        <!-- Step 3: Contact details -->
                        <div class="quote-step" id="step-3" style="display:none;">
                            <h3 style="margin-bottom: 1.5rem; color: var(--color-forest);">Step 3: Contact Details</h3>
                            <div class="form-group">
                                <label for="contact-name">Full Name</label>
                                <input type="text" id="contact-name" required placeholder="John Doe">
                            </div>
                            <div class="form-group">
                                <label for="contact-email">Email Address</label>
                                <input type="email" id="contact-email" required placeholder="john@example.com">
                            </div>
                            <div class="form-group">
                                <label for="contact-phone">Phone Number</label>
                                <input type="tel" id="contact-phone" required placeholder="+1 (555) 0199">
                            </div>
                            <div style="display: flex; gap: 1rem; margin-top: 2rem;">
                                <button type="button" class="btn btn-outline" onclick="nextStep(2)">← Back</button>
                                <button type="submit" class="btn btn-primary">Submit Request</button>
                            </div>
                        </div>

                    </form>
                </div>
            </div>
        </section>
    """
}

# 24. 404 PAGE
PAGES_CONTENT["404.html"] = {
    "title": "404 Page Not Found",
    "desc": "Page not found. The requested URL does not exist on GREENWORLD's landscape directory.",
    "main_content": """
        <section class="page-hero" style="background-image: linear-gradient(to bottom, rgba(26, 59, 43, 0.7), rgba(28, 28, 26, 0.8)), url('assets/images/garden_design_1779252909196.png'); height: 80vh;">
            <div class="container fade-up text-center" style="padding-top: 15vh;">
                <span class="page-hero-subtitle" style="color: var(--color-lime); font-size: 5rem; font-weight: 700;">404</span>
                <h1>Lost in the Wilderness</h1>
                <p style="margin: 0 auto 3rem;">The page you are looking for has been replanted or moved elsewhere.</p>
                <a href="index.html" class="btn btn-primary" style="background-color: var(--color-lime); color: var(--color-forest);">Return to Home</a>
            </div>
        </section>
    """
}

# 25. PRIVACY POLICY
PAGES_CONTENT["privacy-policy.html"] = {
    "title": "Privacy Policy",
    "desc": "GREENWORLD's formal guidelines regarding customer information collection, storage, and privacy protection.",
    "main_content": """
        <section class="page-hero" style="background-image: linear-gradient(to bottom, rgba(26, 59, 43, 0.6), rgba(28, 28, 26, 0.7)), url('assets/images/indoor_plants_1779252871509.png'); height: 40vh;">
            <div class="container fade-up text-center">
                <h1>Privacy Policy</h1>
                <p>How we handle, secure, and protect your personal information.</p>
            </div>
        </section>

        <section class="section">
            <div class="container" style="max-width: 800px;">
                <div class="legal-text fade-up">
                    <p>Last updated: May 22, 2026</p>
                    <h2>1. Information We Collect</h2>
                    <p>We collect personal information that you provide to us directly when requesting quotes, booking consultations, or signing up for our botanical newsletter. This includes name, email, phone number, physical address, and site details.</p>
                    <h2>2. How We Use Information</h2>
                    <p>We use your information to provide design proposals, perform soil and site surveys, send service notifications, schedule maintenance visits, and process payments. We do not sell your personal data to third parties.</p>
                    <h2>3. Data Protection</h2>
                    <p>We implement secure databases and encryption to safeguard client records, estate layout blueprints, and billing information against unauthorized access.</p>
                </div>
            </div>
        </section>
    """
}

# 26. TERMS & CONDITIONS
PAGES_CONTENT["terms.html"] = {
    "title": "Terms & Conditions",
    "desc": "Legal terms of service, payment schedules, warranty policies, and contractor guidelines.",
    "main_content": """
        <section class="page-hero" style="background-image: linear-gradient(to bottom, rgba(26, 59, 43, 0.6), rgba(28, 28, 26, 0.7)), url('assets/images/indoor_plants_1779252871509.png'); height: 40vh;">
            <div class="container fade-up text-center">
                <h1>Terms & Conditions</h1>
                <p>Guidelines, legal agreements, and contract terms governing our projects.</p>
            </div>
        </section>

        <section class="section">
            <div class="container" style="max-width: 800px;">
                <div class="legal-text fade-up">
                    <p>Last updated: May 22, 2026</p>
                    <h2>1. Design Agreements</h2>
                    <p>Our landscape design projects require a 50% retainer before starting site analysis, 3D renderings, and planting blueprints. Retainers are non-refundable once site measurements have occurred.</p>
                    <h2>2. Planting & Work site Policy</h2>
                    <p>Homeowners must ensure our installation teams have access to water outlets and electrical access during site grading and planting hours. GREENWORLD is not liable for existing underground lines not clearly marked on city records.</p>
                    <h2>3. Plant Health Guarantee</h2>
                    <p>We guarantee the health of all trees and shrubs planted by our installation teams for 90 days after delivery, provided that the automated watering systems remain running and soil nutrition parameters are met.</p>
                </div>
            </div>
        </section>
    """
}

# Add default pages mapping (e.g. outdoor-plants, etc.)
# If any pages are missing, define them to make sure all 26 are covered!
# Let's ensure outdoor-plants and nursery are covered. Yes, we already defined them!
# List of generated files:
# 1. index.html
# 2. about.html
# 3. services.html
# 4. landscape-design.html
# 5. garden-design.html
# 6. villa-landscaping.html
# 7. commercial-landscaping.html
# 8. terrace-gardens.html
# 9. indoor-plants.html
# 10. outdoor-plants.html
# 11. nursery.html
# 12. plant-store.html
# 13. maintenance-services.html
# 14. showcase.html
# 15. project-showcase.html
# 16. gallery.html
# 17. case-studies.html
# 18. testimonials.html
# 19. blog.html
# 20. faq.html
# 21. careers.html
# 22. contact.html
# 23. book-consultation.html
# 24. get-quote.html
# 25. 404.html
# 26. privacy-policy.html
# 27. terms.html
# That covers every single page required in the prompt!

# Compile function
def compile_site():
    for filename, page_data in PAGES_CONTENT.items():
        # Set active nav links state
        active_home = "active" if filename == "index.html" else ""
        active_about = "active" if filename == "about.html" else ""
        active_services = "active" if filename in [
            "services.html", "landscape-design.html", "garden-design.html", 
            "villa-landscaping.html", "commercial-landscaping.html", 
            "terrace-gardens.html", "indoor-plants.html", "outdoor-plants.html", 
            "nursery.html", "plant-store.html", "maintenance-services.html"
        ] else ""
        active_showcase = "active" if filename in ["showcase.html", "project-showcase.html", "gallery.html", "case-studies.html", "testimonials.html"] else ""
        active_contact = "active" if filename == "contact.html" else ""

        # Check if header needs scrolled class (home hero starts clear, others start filled)
        header_class = "scrolled" if filename != "index.html" else ""

        # Render HTML
        rendered_html = HTML_TEMPLATE.format(
            title=page_data["title"],
            desc=page_data["desc"],
            header_class=header_class,
            active_home=active_home,
            active_about=active_about,
            active_services=active_services,
            active_showcase=active_showcase,
            active_contact=active_contact,
            main_content=page_data["main_content"]
        )

        # Write to file
        file_path = os.path.join(PROJECT_DIR, filename)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(rendered_html)
        print(f"Compiled: {file_path}")

if __name__ == "__main__":
    compile_site()
