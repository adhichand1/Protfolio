const header = document.querySelector("#site-header");
const menuToggle = document.querySelector(".nav-toggle");
const navigation = document.querySelector("#navmenu");
const navigationLinks = [...document.querySelectorAll(".nav-link")];

function updateHeaderScroll() {
    if (!header) return;
    header.classList.toggle("is-scrolled", window.scrollY > 36);
}

window.addEventListener("scroll", updateHeaderScroll, { passive: true });
updateHeaderScroll();

function closeNavigation() {
    if (!navigation || !menuToggle) return;
    navigation.classList.remove("is-open");
    menuToggle.setAttribute("aria-expanded", "false");
    menuToggle.setAttribute("aria-label", "Open navigation");
}

if (menuToggle && navigation) {
    menuToggle.addEventListener("click", () => {
        const isOpen = menuToggle.getAttribute("aria-expanded") === "true";
        menuToggle.setAttribute("aria-expanded", String(!isOpen));
        menuToggle.setAttribute("aria-label", isOpen ? "Open navigation" : "Close navigation");
        navigation.classList.toggle("is-open", !isOpen);
    });
}

navigationLinks.forEach((link) => {
    link.addEventListener("click", () => {
        closeNavigation();
    });
});

// Scrollspy for active navbar section link
function initScrollSpy() {
    const links = navigationLinks.filter((link) => link.hash && link.hash.startsWith("#"));
    const sections = links.map((link) => document.querySelector(link.hash)).filter(Boolean);
    if (!sections.length) return;

    const updateActive = () => {
        const marker = window.innerHeight * 0.35;
        let current = sections[0];

        sections.forEach((section) => {
            if (section.getBoundingClientRect().top <= marker) {
                current = section;
            }
        });

        if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 4) {
            current = sections[sections.length - 1];
        }

        links.forEach((link) => {
            const active = link.hash === `#${current.id}`;
            link.classList.toggle("is-active", active);
            if (active) {
                link.setAttribute("aria-current", "location");
            } else {
                link.removeAttribute("aria-current");
            }
        });
    };

    window.addEventListener("scroll", updateActive, { passive: true });
    window.addEventListener("resize", updateActive);
    updateActive();
}

// Safe scroll-reveal observer (never leaves sections invisible)
function initRevealObserver() {
    const revealElements = [...document.querySelectorAll(".reveal")];
    if (!revealElements.length) return;

    if (!("IntersectionObserver" in window)) {
        revealElements.forEach((el) => el.classList.add("is-visible"));
        return;
    }

    document.documentElement.classList.add("js-reveal-ready");

    const observer = new IntersectionObserver(
        (entries) => {
            entries.forEach((entry) => {
                if (entry.isIntersecting) {
                    entry.target.classList.add("is-visible");
                    observer.unobserve(entry.target);
                }
            });
        },
        { threshold: 0.02, rootMargin: "80px 0px 80px 0px" },
    );

    revealElements.forEach((el) => observer.observe(el));

    // Safety fallback for fast jumps or very tall viewports
    window.setTimeout(() => {
        revealElements.forEach((el) => {
            const rect = el.getBoundingClientRect();
            if (rect.top < window.innerHeight + 120) {
                el.classList.add("is-visible");
            }
        });
    }, 350);
}

// Project domain filter tabs + keyboard navigation
let filterRun = 0;

function selectProjectFilter(category) {
    const tablist = document.querySelector("#project-tabs");
    const container = document.querySelector("#projects-container");
    if (!tablist || !container) return;

    const tabs = [...tablist.querySelectorAll(".project-tab")];
    const targetTab = tabs.find((tab) => tab.dataset.filter === category) || tabs[0];
    if (!targetTab) return;

    tabs.forEach((tab) => {
        const selected = tab === targetTab;
        tab.classList.toggle("is-active", selected);
        tab.setAttribute("aria-selected", String(selected));
        tab.tabIndex = selected ? 0 : -1;
    });

    container.setAttribute("aria-labelledby", targetTab.id);

    const run = ++filterRun;
    const cards = [...container.querySelectorAll(".case-card")];
    const matches = (card) => category === "all" || card.dataset.category === category;

    cards.forEach((card) => {
        if (!matches(card)) {
            card.classList.add("is-filtered");
        }
    });

    window.setTimeout(() => {
        if (run !== filterRun) return;
        cards.forEach((card) => {
            if (matches(card)) {
                card.hidden = false;
                card.classList.add("is-visible");
                void card.offsetWidth;
                card.classList.remove("is-filtered");
            } else {
                card.hidden = true;
            }
        });
    }, 180);
}

function initProjectTabs() {
    const tablist = document.querySelector("#project-tabs");
    if (!tablist) return;

    const tabs = [...tablist.querySelectorAll(".project-tab")];
    tabs.forEach((tab) => {
        tab.addEventListener("click", () => {
            selectProjectFilter(tab.dataset.filter);
        });
    });

    tablist.addEventListener("keydown", (event) => {
        const idx = tabs.indexOf(document.activeElement);
        if (idx === -1) return;

        let next = null;
        if (event.key === "ArrowRight") next = tabs[(idx + 1) % tabs.length];
        if (event.key === "ArrowLeft") next = tabs[(idx - 1 + tabs.length) % tabs.length];
        if (event.key === "Home") next = tabs[0];
        if (event.key === "End") next = tabs[tabs.length - 1];

        if (next) {
            event.preventDefault();
            next.focus();
            selectProjectFilter(next.dataset.filter);
        }
    });
}

// Click-to-section redirects with optional project filter + card highlight pulse
function initJumpLinks() {
    document.querySelectorAll("[data-jump-filter], [data-jump-card], [data-jump-section]").forEach((trigger) => {
        trigger.addEventListener("click", (event) => {
            const filter = trigger.dataset.jumpFilter;
            const cardId = trigger.dataset.jumpCard;
            const targetHref = trigger.getAttribute("href");
            const targetEl = cardId
                ? document.getElementById(cardId)
                : targetHref && targetHref.startsWith("#")
                    ? document.querySelector(targetHref)
                    : null;

            if (!targetEl) return;

            if (filter) {
                event.preventDefault();
                selectProjectFilter(filter);
                window.setTimeout(() => {
                    targetEl.classList.add("is-visible");
                    targetEl.scrollIntoView({ behavior: "smooth", block: "start" });
                    if (cardId) {
                        targetEl.classList.remove("is-pulsed");
                        void targetEl.offsetWidth;
                        targetEl.classList.add("is-pulsed");
                    }
                }, 210);
            }
        });
    });
}

// Interactive Reverse-Flow Explorer tabs
function initReverseFlowTabs() {
    const tabs = [...document.querySelectorAll(".reverse-tab")];
    const panels = [...document.querySelectorAll(".reverse-panel")];
    if (!tabs.length || !panels.length) return;

    tabs.forEach((tab) => {
        tab.addEventListener("click", () => {
            const stepKey = tab.dataset.step;
            tabs.forEach((t) => {
                const active = t === tab;
                t.classList.toggle("is-active", active);
                t.setAttribute("aria-selected", String(active));
            });

            panels.forEach((panel) => {
                const active = panel.id === `rpanel-${stepKey}`;
                panel.hidden = !active;
                panel.classList.toggle("is-active", active);
            });
        });
    });
}

document.addEventListener("DOMContentLoaded", () => {
    initScrollSpy();
    initRevealObserver();
    initProjectTabs();
    initJumpLinks();
    initReverseFlowTabs();
});
