// RadhMakesGames portfolio: progressive enhancements. Every page works without this file.
(() => {
    "use strict";
    const root = document.documentElement;
    const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
    const finePointer = matchMedia("(hover: hover) and (pointer: fine)").matches;
    const headerH = () => document.querySelector(".site-header")?.offsetHeight || 0;

    /* ── Smooth scrolling ──────────────────────────────
       Mouse wheel and keyboard ease toward their target instead of jumping.
       The easing is time-based, so it feels the same at 60 Hz and 144 Hz.
       Touch devices keep their native scrolling, which is already smooth. */
    let scrollToY = (y) => window.scrollTo({ top: y, behavior: "smooth" });
    if (finePointer) {
        root.classList.add("smooth");
        const TAU = 120; // ms; higher = floatier
        let target = scrollY;
        let current = scrollY;
        let running = false;
        let lastT = 0;
        const maxY = () => root.scrollHeight - innerHeight;
        const tick = (t) => {
            const dt = Math.min(64, t - (lastT || t - 16));
            lastT = t;
            current += (target - current) * (1 - Math.exp(-dt / TAU));
            if (Math.abs(target - current) < 0.4) {
                current = target;
                running = false;
            }
            window.scrollTo(0, current);
            if (running) requestAnimationFrame(tick);
        };
        scrollToY = (y) => {
            target = Math.max(0, Math.min(maxY(), y));
            if (!running) {
                running = true;
                current = scrollY;
                lastT = 0;
                requestAnimationFrame(tick);
            }
        };
        const scrollBy = (d) => scrollToY((running ? target : scrollY) + d);
        const scrollableParent = (el) => {
            for (; el && el !== document.body; el = el.parentElement) {
                if (el.scrollHeight > el.clientHeight + 1 && /(auto|scroll)/.test(getComputedStyle(el).overflowY)) return true;
            }
            return false;
        };
        const blocked = () => root.classList.contains("intro-on") || document.querySelector("dialog[open], .site-nav.is-open");
        addEventListener(
            "wheel",
            (e) => {
                if (e.ctrlKey || e.defaultPrevented || blocked() || scrollableParent(e.target)) return;
                e.preventDefault();
                const unit = e.deltaMode === 1 ? 40 : e.deltaMode === 2 ? innerHeight : 1;
                scrollBy(e.deltaY * unit);
            },
            { passive: false },
        );
        addEventListener("keydown", (e) => {
            if (e.defaultPrevented || e.altKey || e.ctrlKey || e.metaKey || blocked()) return;
            const el = document.activeElement;
            if (el && (el.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(el.tagName))) return;
            if (e.key === " " && el && /^(BUTTON|SUMMARY)$/.test(el.tagName)) return;
            const page = innerHeight - headerH() - 60;
            const moves = { ArrowDown: 140, ArrowUp: -140, PageDown: page, PageUp: -page, " ": e.shiftKey ? -page : page };
            if (e.key in moves) scrollBy(moves[e.key]);
            else if (e.key === "Home") scrollToY(0);
            else if (e.key === "End") scrollToY(maxY());
            else return;
            e.preventDefault();
        });
        // Scrollbar dragging or find-in-page move the page natively: follow them.
        addEventListener(
            "scroll",
            () => {
                if (!running && Math.abs(scrollY - current) > 1) target = current = scrollY;
            },
            { passive: true },
        );
        addEventListener("pointerdown", (e) => {
            if (e.target === root || e.clientX >= root.clientWidth) {
                running = false; // grabbing the scrollbar
                target = current = scrollY;
            }
        });
        addEventListener("resize", () => (target = Math.min(target, maxY())));
    }

    /* Same-page anchor links glide to their section */
    document.addEventListener("click", (e) => {
        const a = e.target.closest('a[href*="#"]');
        if (!a || e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey) return;
        const url = new URL(a.href, location.href);
        if (url.pathname !== location.pathname || !url.hash) return;
        const el = document.getElementById(decodeURIComponent(url.hash.slice(1)));
        if (!el) return;
        e.preventDefault();
        scrollToY(el.getBoundingClientRect().top + scrollY - (el.id === "main" ? 0 : headerH() + 8));
        history.pushState(null, "", url.hash);
        if (!el.hasAttribute("tabindex") && !/^(A|BUTTON|INPUT|SUMMARY)$/.test(el.tagName)) el.setAttribute("tabindex", "-1");
        el.focus({ preventScroll: true });
    });

    /* ── Mobile navigation ────────────────────────── */
    const menuBtn = document.querySelector(".menu-btn");
    const nav = document.getElementById("site-nav");
    if (menuBtn && nav) {
        const setOpen = (open) => {
            menuBtn.setAttribute("aria-expanded", String(open));
            menuBtn.textContent = open ? "Close" : "Menu";
            nav.classList.toggle("is-open", open);
        };
        menuBtn.addEventListener("click", () => setOpen(menuBtn.getAttribute("aria-expanded") !== "true"));
        nav.addEventListener("click", (e) => e.target.closest("a") && setOpen(false));
        document.addEventListener("keydown", (e) => {
            if (e.key === "Escape" && nav.classList.contains("is-open")) {
                setOpen(false);
                menuBtn.focus();
            }
        });
        matchMedia("(min-width: 800px)").addEventListener("change", () => setOpen(false));
    }

    /* ── CRT intro: click the screen, static, zoom into the game world ── */
    const intro = document.getElementById("intro");
    if (intro && root.classList.contains("intro-on")) {
        const stage = intro.querySelector(".intro-stage");
        const screen = intro.querySelector(".tv-screen");
        const canvas = intro.querySelector(".tv-noise");
        const ctx = canvas.getContext("2d");
        const outside = [...document.body.children].filter((el) => el !== intro && el.tagName !== "SCRIPT");
        outside.forEach((el) => (el.inert = true));

        // TV static: frames of random grey pixels, built one per tick (no long task), then cycled
        const frames = [];
        const makeFrame = () => {
            const img = ctx.createImageData(canvas.width, canvas.height);
            const px = new Uint32Array(img.data.buffer);
            for (let i = 0; i < px.length; i++) {
                const v = (40 + Math.random() * 150) | 0; // narrow range: grainy, not harsh
                px[i] = 0xff000000 | (v << 16) | (v << 8) | v;
            }
            frames.push(img);
            return img;
        };
        let noiseOn = true;
        let last = 0;
        let frame = 0;
        const noise = (t) => {
            if (!noiseOn) return;
            if (t - last > (intro.classList.contains("is-on") ? 50 : 120)) {
                last = t;
                const img = frames.length < 8 ? makeFrame() : frames[(frame = (frame + 1 + ((Math.random() * 6) | 0)) % 8)];
                ctx.putImageData(img, 0, 0);
            }
            requestAnimationFrame(noise);
        };
        requestAnimationFrame(noise);

        let finished = false;
        const finish = () => {
            if (finished) return;
            finished = true;
            try {
                sessionStorage.setItem("rmg-intro", "1");
            } catch (_) {}
            outside.forEach((el) => (el.inert = false));
            root.classList.add("entering");
            intro.classList.add("is-leaving");
            setTimeout(
                () => {
                    noiseOn = false;
                    root.classList.remove("intro-on");
                    intro.remove();
                    document.getElementById("hero-title")?.focus({ preventScroll: true });
                    setTimeout(() => root.classList.remove("entering"), 1300);
                },
                480,
            );
        };

        const zoomIn = () => {
            const r = screen.getBoundingClientRect();
            const cx = r.left + r.width / 2;
            const cy = r.top + r.height / 2;
            const scale = Math.max(innerWidth / r.width, innerHeight / r.height) * 1.12;
            stage.style.transformOrigin = `${cx}px ${cy}px`;
            stage.style.transform = `translate(${innerWidth / 2 - cx}px, ${innerHeight / 2 - cy}px) scale(${scale})`;
            intro.classList.add("is-zooming");
            const done = (e) => {
                if (e && e.target !== stage) return;
                stage.removeEventListener("transitionend", done);
                finish();
            };
            stage.addEventListener("transitionend", done);
            setTimeout(done, 1500); // fallback if transitionend never fires
        };

        const powerOn = () => {
            if (intro.classList.contains("is-on")) return;
            intro.classList.add("is-on");
            setTimeout(zoomIn, 520);
        };
        screen.addEventListener("click", powerOn);
        intro.querySelector(".intro-skip").addEventListener("click", finish);
        document.addEventListener("keydown", (e) => {
            if (finished) return;
            if (e.key === "Escape") finish();
            else if ((e.key === "Enter" || e.key === " ") && document.activeElement === document.body) {
                e.preventDefault();
                powerOn();
            }
        });
    }

    /* ── Hero grid: the cell under the cursor lights up ── */
    const grid = document.querySelector(".hero-bg");
    if (grid && finePointer) {
        const hero = grid.parentElement;
        let raf = 0;
        let mx = 0;
        let my = 0;
        hero.addEventListener("pointermove", (e) => {
            const r = grid.getBoundingClientRect();
            mx = e.clientX - r.left;
            my = e.clientY - r.top;
            if (raf) return;
            raf = requestAnimationFrame(() => {
                raf = 0;
                const cell = parseFloat(getComputedStyle(grid).getPropertyValue("--cell")) || 64;
                grid.style.setProperty("--mx", mx + "px");
                grid.style.setProperty("--my", my + "px");
                grid.querySelector(".hero-cell").style.transform =
                    `translate(${Math.floor(mx / cell) * cell - 1}px, ${Math.floor(my / cell) * cell - 1}px)`;
                grid.classList.add("is-live");
            });
        });
        hero.addEventListener("pointerleave", () => {
            grid.classList.remove("is-live");
            grid.style.setProperty("--mx", "-500px");
            grid.style.setProperty("--my", "-500px");
        });
    }

    /* ── Gameplay loops: silent, play only while visible, always pausable ── */
    const loops = [...document.querySelectorAll("video[data-loop]")];
    const userPaused = new WeakSet();
    const label = (v, btn) => {
        btn.textContent = v.paused ? "▶ Play" : "❚❚ Pause";
        btn.setAttribute("aria-label", (v.paused ? "Play " : "Pause ") + v.dataset.loop);
    };
    for (const v of loops) {
        const btn = v.parentElement.querySelector(".video-toggle");
        if (!btn) continue;
        btn.hidden = false;
        label(v, btn);
        btn.addEventListener("click", () => {
            if (v.paused) {
                userPaused.delete(v);
                v.play().catch(() => {});
            } else {
                userPaused.add(v);
                v.pause();
            }
        });
        v.addEventListener("play", () => label(v, btn));
        v.addEventListener("pause", () => label(v, btn));
    }
    if ("IntersectionObserver" in window && loops.length) {
        const io = new IntersectionObserver(
            (entries) => {
                for (const { target: v, isIntersecting } of entries) {
                    if (isIntersecting && !userPaused.has(v)) {
                        if (v.preload === "none") v.preload = "auto";
                        v.play().catch(() => {});
                    } else if (!isIntersecting) v.pause();
                }
            },
            { threshold: 0.35 },
        );
        loops.forEach((v) => io.observe(v));
    }
})();
