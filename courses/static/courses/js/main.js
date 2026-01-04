document.addEventListener("DOMContentLoaded", () => {
  // Mobile menu toggle
  const mobileMenuToggle = document.getElementById("mobileMenuToggle");
  const mainNav = document.getElementById("mainNav");
  
  if (mobileMenuToggle) {
    mobileMenuToggle.addEventListener("click", () => {
      mainNav.classList.toggle("active");
      const icon = mobileMenuToggle.querySelector("i");
      icon.classList.toggle("fa-bars");
      icon.classList.toggle("fa-times");
    });
  }
  
  // User dropdown toggle
  const userToggle = document.getElementById("userToggle");
  const dropdownMenu = document.getElementById("dropdownMenu");
  
  if (userToggle) {
    userToggle.addEventListener("click", (e) => {
      e.stopPropagation();
      dropdownMenu.classList.toggle("active");
    });
    
    // Close dropdown when clicking outside
    document.addEventListener("click", (e) => {
      if (!userToggle.contains(e.target) && !dropdownMenu.contains(e.target)) {
        dropdownMenu.classList.remove("active");
      }
    });
  }
  
  // Contact modal
  const contactModal = document.getElementById("contactModal");
  const contactBtn = document.querySelector(".btn-contact");
  const closeBtn = document.querySelector(".close");
  
  if (contactBtn && contactModal) {
    contactBtn.addEventListener("click", () => {
      contactModal.style.display = "flex";
      document.body.style.overflow = "hidden";
    });
    
    closeBtn.addEventListener("click", () => {
      contactModal.style.display = "none";
      document.body.style.overflow = "auto";
    });
    
    window.addEventListener("click", (e) => {
      if (e.target === contactModal) {
        contactModal.style.display = "none";
        document.body.style.overflow = "auto";
      }
    });
  }
  
  // Logout functionality
  const logoutModal = document.getElementById("logoutModal");
  const logoutBtn = document.querySelector(".logout");
  const cancelLogout = document.getElementById("cancelLogout");
  const confirmLogout = document.getElementById("confirmLogout");
  
  if (logoutBtn) {
    logoutBtn.addEventListener("click", (e) => {
      e.preventDefault();
      logoutModal.style.display = "flex";
      document.body.style.overflow = "hidden";
    });
    
    if (cancelLogout) {
      cancelLogout.addEventListener("click", () => {
        logoutModal.style.display = "none";
        document.body.style.overflow = "auto";
      });
    }
    
    if (confirmLogout) {
      confirmLogout.addEventListener("click", () => {
        // In a real app, you would call your logout API here
        alert("Logging out... Redirecting to login page.");
        // Simulate redirect after logout
        setTimeout(() => {
          window.location.href = "login.html";
        }, 1000);
      });
    }
    
    // Close modal when clicking outside
    window.addEventListener("click", (e) => {
      if (e.target === logoutModal) {
        logoutModal.style.display = "none";
        document.body.style.overflow = "auto";
      }
    });
  }
  
  // Smooth scroll for anchor links
  document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener("click", function(e) {
      if (this.getAttribute("href") === "#") return;
      
      e.preventDefault();
      const targetId = this.getAttribute("href");
      
      if (targetId === "#footer") {
        const footer = document.querySelector(targetId);
        if (footer) {
          footer.scrollIntoView({ behavior: "smooth" });
        }
      }
    });
  });
  
  // Close mobile menu when clicking a link
  document.querySelectorAll(".nav-link").forEach(link => {
    link.addEventListener("click", () => {
      if (window.innerWidth <= 900) {
        mainNav.classList.remove("active");
        const icon = mobileMenuToggle.querySelector("i");
        icon.classList.remove("fa-times");
        icon.classList.add("fa-bars");
      }
    });
  });
  
  // Add active class to current page in navigation
  const currentPage = window.location.pathname.split("/").pop();
  document.querySelectorAll(".nav-link").forEach(link => {
    const linkPage = link.getAttribute("href");
    if (linkPage === currentPage || 
        (currentPage === "" && linkPage === "index.html") ||
        (currentPage === "index.html" && linkPage === "index.html")) {
      link.classList.add("active");
    }
  });
  
  // Form submission handling
  const contactForm = document.querySelector(".contact-form");
  if (contactForm) {
    contactForm.addEventListener("submit", (e) => {
      e.preventDefault();
      
      // Get form data
      const formData = new FormData(contactForm);
      const data = Object.fromEntries(formData);
      
      // In a real app, you would send this to your backend
      console.log("Form submitted:", data);
      
      // Show success message
      alert("Thank you! Your message has been sent. We'll get back to you soon.");
      
      // Close modal
      contactModal.style.display = "none";
      document.body.style.overflow = "auto";
      
      // Reset form
      contactForm.reset();
    });
  }
  
  // Add animation on scroll
  const animateOnScroll = () => {
    const elements = document.querySelectorAll(".news-card, .feature, .app-feature");
    
    elements.forEach(element => {
      const elementTop = element.getBoundingClientRect().top;
      const windowHeight = window.innerHeight;
      
      if (elementTop < windowHeight - 100) {
        element.style.opacity = "1";
        element.style.transform = "translateY(0)";
      }
    });
  };
  
  // Set initial state for animated elements
  document.querySelectorAll(".news-card, .feature, .app-feature").forEach(el => {
    el.style.opacity = "0";
    el.style.transform = "translateY(20px)";
    el.style.transition = "opacity 0.5s ease, transform 0.5s ease";
  });
  
  // Run on load and scroll
  window.addEventListener("load", animateOnScroll);
  window.addEventListener("scroll", animateOnScroll);
});