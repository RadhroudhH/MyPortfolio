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
        const blocked = () => root.classList.contains("intro-on") || root.classList.contains("zoom-open") || document.querySelector("dialog[open], .site-nav.is-open");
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

    /* ── Header: sits under the hero on the homepage, sticks once scrolled to ── */
    const siteHeader = document.querySelector(".site-header");
    const heroSection = document.querySelector(".hero");
    if (siteHeader && siteHeader.classList.contains("is-home") && heroSection && "IntersectionObserver" in window) {
        // The header is stuck exactly when the hero has scrolled out of view above it.
        // (-2px top margin: a hero edge resting exactly on y=0 counts as gone.)
        new IntersectionObserver(([entry]) => siteHeader.classList.toggle("is-stuck", !entry.isIntersecting && entry.boundingClientRect.top < 0), {
            rootMargin: "-2px 0px 0px 0px",
        }).observe(heroSection);
    }

    /* Section on screen = current nav item (homepage only) */
    const navLinks = [...document.querySelectorAll('.nav-list a[href^="#"]')];
    if (navLinks.length && "IntersectionObserver" in window) {
        const byId = new Map(navLinks.map((a) => [a.getAttribute("href").slice(1), a]));
        const spy = new IntersectionObserver(
            (entries) => {
                for (const { target, isIntersecting } of entries) {
                    if (!isIntersecting) continue;
                    navLinks.forEach((a) => a.removeAttribute("aria-current"));
                    byId.get(target.id)?.setAttribute("aria-current", "location");
                }
            },
            { rootMargin: "-45% 0px -50% 0px" },
        );
        byId.forEach((_, id) => {
            const el = document.getElementById(id);
            if (el) spy.observe(el);
        });
        if (heroSection) {
            new IntersectionObserver(([e]) => e.isIntersecting && navLinks.forEach((a) => a.removeAttribute("aria-current")), {
                rootMargin: "-45% 0px -50% 0px",
            }).observe(heroSection);
        }
    }

    /* ── Mobile navigation ────────────────────────── */
    const menuBtn = document.querySelector(".menu-btn");
    const nav = document.getElementById("site-nav");
    if (menuBtn && nav) {
        const setOpen = (open) => {
            // Under the hero the dropdown would open below the screen: bring the header to the top first.
            if (open && siteHeader && siteHeader.getBoundingClientRect().top > 0) {
                window.scrollTo({ top: siteHeader.getBoundingClientRect().top + scrollY, behavior: "instant" });
            }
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
        // Idle: one frame, drawn once. CSS shakes it around (compositor only, no repaint),
        // which reads as flickering static at almost no cost. Live redraws only run once
        // the TV is switched on, for the 2 seconds of the zoom.
        ctx.putImageData(makeFrame(), 0, 0);
        let noiseOn = false;
        let last = 0;
        let frame = 0;
        const noise = (t) => {
            if (!noiseOn) return;
            if (t - last > 50) {
                last = t;
                const img = frames.length < 8 ? makeFrame() : frames[(frame = (frame + 1 + ((Math.random() * 6) | 0)) % 8)];
                ctx.putImageData(img, 0, 0);
            }
            requestAnimationFrame(noise);
        };
        const startNoise = () => {
            if (noiseOn) return;
            noiseOn = true;
            clearInterval(idleTimer);
            canvas.style.transform = "";
            requestAnimationFrame(noise);
        };
        // Idle TV: jump the static around and blink "Press start" ~7 times a second.
        // A timer only produces a frame when something changes; a CSS animation ticks every frame.
        const title = intro.querySelector(".tv-title");
        let tick = 0;
        const idleTimer = setInterval(() => {
            canvas.style.transform = `translate(${((Math.random() * 6) | 0) - 3}%, ${((Math.random() * 6) | 0) - 3}%)`;
            if (++tick % 6 === 0) title.classList.toggle("is-dim");
        }, 140);

        let finished = false;
        const finish = () => {
            if (finished) return;
            finished = true;
            clearInterval(idleTimer);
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
            startNoise();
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

    /* ── Hero grid: a weighted cursor dents the grid into depth ──
       Hover: a soft pressure dent that trails the cursor (it has weight): the grid sinks
       straight toward the pressure point, no twist. Press: it sinks deeper.
       Release: it springs back with a slight overshoot and a gentle ripple.
       Drawn on a canvas; the CSS grid underneath is the fallback without JavaScript. */
    const gridEl = document.querySelector(".hero-bg");
    const canvas = gridEl && document.createElement("canvas");
    const ctx = canvas && canvas.getContext("2d");
    if (ctx) {
        const hero = gridEl.parentElement;
        canvas.className = "hero-canvas";
        gridEl.prepend(canvas);
        gridEl.classList.add("has-canvas");

        const CELL = 64; // matches the CSS grid
        const STEP = 16; // line sampling, px
        const SIGMA = 150; // dent radius
        const PULL = 0.34; // how far points sink toward the pressure point
        const K = 170; // spring stiffness
        const DAMP = 11; // spring damping (under-damped: it jiggles)
        let w = 0;
        let h = 0;
        let dpr = 1;
        let tx = -9999; // pointer
        let ty = -9999;
        let cx = -9999; // dent centre, trails the pointer
        let cy = -9999;
        let hover = 0; // light intensity 0..1
        let hovering = false;
        let pressed = false;
        let amp = 0; // dent depth (spring)
        let vel = 0;
        const ripples = []; // {x, y, age, a}
        let running = false;
        let last = 0;
        let baseStroke = "rgba(255,255,255,0.055)";

        const resize = () => {
            const r = gridEl.getBoundingClientRect();
            // Faint 1px lines don't need high-DPI pixels; 1x keeps the canvas small and cheap to redraw.
            dpr = 1;
            w = r.width;
            h = r.height;
            canvas.width = Math.round(w * dpr);
            canvas.height = Math.round(h * dpr);
            // The grid fades out toward the bottom: done in the line colour, not with a CSS mask
            // (a mask makes the browser re-composite the whole hero on every frame).
            baseStroke = ctx.createLinearGradient(0, 0, 0, h);
            baseStroke.addColorStop(0, "rgba(255,255,255,0.055)");
            baseStroke.addColorStop(0.4, "rgba(255,255,255,0.055)");
            baseStroke.addColorStop(0.96, "rgba(255,255,255,0)");
            draw();
        };

        // Where a grid point ends up, and how deep it sits.
        const warp = (x, y) => {
            const dx = x - cx;
            const dy = y - cy;
            let z = amp * Math.exp(-(dx * dx + dy * dy) / (2 * SIGMA * SIGMA));
            for (const rp of ripples) {
                const r = Math.hypot(x - rp.x, y - rp.y);
                const front = rp.age * 620;
                if (r < front) {
                    const behind = front - r;
                    z += rp.a * Math.exp(-rp.age * 3.2) * Math.sin(behind * 0.045) * Math.exp(-behind / 200);
                }
            }
            // Pressure: every point moves straight toward the centre in proportion to its depth.
            const s = 1 - PULL * z;
            return [cx + dx * s, cy + dy * s];
        };

        const draw = () => {
            ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
            ctx.clearRect(0, 0, w, h);
            const lines = new Path2D();
            for (let x = -1; x <= w + CELL; x += CELL) {
                for (let y = 0; y <= h + STEP; y += STEP) {
                    const [px, py] = warp(x, y);
                    y === 0 ? lines.moveTo(px, py) : lines.lineTo(px, py);
                }
            }
            for (let y = -1; y <= h + CELL; y += CELL) {
                for (let x = 0; x <= w + STEP; x += STEP) {
                    const [px, py] = warp(x, y);
                    x === 0 ? lines.moveTo(px, py) : lines.lineTo(px, py);
                }
            }
            ctx.lineWidth = 1;
            ctx.strokeStyle = baseStroke;
            ctx.stroke(lines);

            const glow = Math.min(0.9, 0.5 * hover + 0.3 * Math.max(0, amp));
            if (glow > 0.01) {
                // Depth: a faint shadow pools in the dent
                const shade = ctx.createRadialGradient(cx, cy, 0, cx, cy, SIGMA * 1.6);
                shade.addColorStop(0, `rgba(0,0,0,${0.35 * Math.max(0, amp)})`);
                shade.addColorStop(1, "rgba(0,0,0,0)");
                ctx.fillStyle = shade;
                const R = SIGMA * 1.6; // paint only where the shadow is, not the whole canvas
                ctx.fillRect(cx - R, cy - R, 2 * R, 2 * R);
                // Light: mint lines around the cursor (same path, radial stroke)
                const light = ctx.createRadialGradient(cx, cy, 0, cx, cy, 240);
                light.addColorStop(0, `rgba(0,229,160,${glow})`);
                light.addColorStop(1, "rgba(0,229,160,0)");
                ctx.strokeStyle = light;
                ctx.save();
                ctx.beginPath();
                ctx.arc(cx, cy, 240, 0, Math.PI * 2); // the glow is transparent past 240px: don't paint it there
                ctx.clip();
                ctx.stroke(lines);
                ctx.restore();
                // The cell under the cursor, warped with everything else
                const i = Math.floor((cx + 1) / CELL) * CELL - 1;
                const j = Math.floor((cy + 1) / CELL) * CELL - 1;
                const quad = new Path2D();
                const corners = [
                    [i, j],
                    [i + CELL, j],
                    [i + CELL, j + CELL],
                    [i, j + CELL],
                ];
                corners.forEach(([x, y], k) => {
                    // subdivide each edge so the cell bends with the grid
                    const [nx, ny] = corners[(k + 1) % 4];
                    for (let t = 0; t < 1; t += 0.25) {
                        const [px, py] = warp(x + (nx - x) * t, y + (ny - y) * t);
                        k === 0 && t === 0 ? quad.moveTo(px, py) : quad.lineTo(px, py);
                    }
                });
                quad.closePath();
                ctx.fillStyle = `rgba(0,229,160,${0.1 * hover})`;
                ctx.fill(quad);
                ctx.strokeStyle = `rgba(0,229,160,${0.7 * hover})`;
                ctx.stroke(quad);
            }
        };

        const tick = (t) => {
            // 30 fps is plenty for a dent that already trails the cursor, and halves the drawing work.
            if (last && t - last < 30) {
                requestAnimationFrame(tick);
                return;
            }
            const dt = Math.min(0.05, (t - (last || t)) / 1000);
            last = t;
            const follow = 1 - Math.exp(-dt / 0.09); // the dent trails the pointer: weight
            cx += (tx - cx) * follow;
            cy += (ty - cy) * follow;
            hover += ((hovering || pressed ? 1 : 0) - hover) * (1 - Math.exp(-dt / 0.12));
            const target = pressed ? 1 : hovering ? 0.42 : 0;
            vel += (K * (target - amp) - DAMP * vel) * dt;
            amp += vel * dt;
            for (const rp of ripples) rp.age += dt;
            while (ripples.length && ripples[0].age > 2.2) ripples.shift();
            draw();
            // Stop drawing once nothing moves (cursor resting counts as settled); any input wakes it again.
            const settled =
                Math.abs(amp - target) < 0.002 &&
                Math.abs(vel) < 0.002 &&
                !ripples.length &&
                Math.abs(hover - (hovering || pressed ? 1 : 0)) < 0.003 &&
                Math.abs(tx - cx) < 0.2 &&
                Math.abs(ty - cy) < 0.2;
            if (settled) {
                running = false;
                last = 0;
                return;
            }
            requestAnimationFrame(tick);
        };
        const wake = () => {
            if (!running) {
                running = true;
                requestAnimationFrame(tick);
            }
        };
        const at = (e) => {
            const r = gridEl.getBoundingClientRect();
            tx = e.clientX - r.left;
            ty = e.clientY - r.top;
        };

        hero.addEventListener("pointermove", (e) => {
            at(e);
            if (e.pointerType === "mouse") hovering = true;
            if (cx < -9000) {
                cx = tx;
                cy = ty;
            }
            wake();
        });
        hero.addEventListener("pointerdown", (e) => {
            if (e.button !== 0) return;
            at(e);
            if (e.pointerType !== "mouse") {
                cx = tx; // touch: the dent starts right under the finger
                cy = ty;
            }
            pressed = true;
            wake();
        });
        const release = () => {
            if (!pressed) return;
            pressed = false;
            ripples.push({ x: cx, y: cy, age: 0, a: 0.08 + 0.17 * Math.max(0, amp) });
            wake();
        };
        addEventListener("pointerup", release);
        addEventListener("pointercancel", release);
        hero.addEventListener("pointerleave", (e) => {
            if (e.pointerType === "mouse") hovering = false;
            release();
            wake();
        });

        new ResizeObserver(resize).observe(gridEl);    }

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

    /* ── Zoom viewer (same logic as the Amen DVD site) ──
       Click a picture or video: it grows from where it sits into a centred viewer.
       Click it: zoom to its real resolution (2x to 4x) and move the pointer to look around.
       The pointer maps to the picture with a margin, so its edges are reachable before the
       cursor hits the screen edge. Click again: zoom out. Background, Esc or Close: back to its spot. */
    const EDGE = 0.15; // fraction of the screen on each side that already shows the picture's edge
    const targets = [];
    document.querySelectorAll(".frame").forEach((frame) => {
        if (frame.closest(".work-card") || frame.classList.contains("loop-diagram")) return;
        const media = frame.querySelector(":scope > img, :scope > video");
        if (!media) return;
        const link = frame.closest("a"); // gallery images link to their full-size file
        const trigger = link || frame;
        if (!link) {
            frame.tabIndex = 0;
            frame.setAttribute("role", "button");
            frame.setAttribute("aria-label", "Enlarge: " + (media.alt || media.getAttribute("aria-label") || "image"));
        }
        frame.classList.add("is-zoomable");
        targets.push({ trigger, frame, media, full: link ? link.href : null });
    });

    if (targets.length) {
        const box = document.createElement("div");
        box.className = "zoom";
        box.setAttribute("role", "dialog");
        box.setAttribute("aria-modal", "true");
        box.setAttribute("aria-label", "Media viewer");
        box.innerHTML =
            '<div class="zoom-stage"></div>' +
            '<button class="zoom-close btn btn-secondary" type="button">Close <span aria-hidden="true">×</span></button>' +
            '<p class="zoom-hint">Click to zoom in, move to look around. Esc to close.</p>';
        document.body.appendChild(box);
        const stage = box.querySelector(".zoom-stage");
        const closeBtn = box.querySelector(".zoom-close");
        let current = null; // {frame, media, el}
        let zoomed = false;
        let opener = null;

        const fitRect = (ratio) => {
            const pad = innerWidth < 600 ? 16 : 48;
            const maxW = innerWidth - pad * 2;
            const maxH = innerHeight - pad * 2 - 56; // room for the hint and close button
            let w = maxW;
            let h = w / ratio;
            if (h > maxH) {
                h = maxH;
                w = h * ratio;
            }
            return { left: (innerWidth - w) / 2, top: (innerHeight - h) / 2, width: w, height: h };
        };
        const place = (r) => Object.assign(stage.style, { left: r.left + "px", top: r.top + "px", width: r.width + "px", height: r.height + "px" });
        // FLIP: the stage sits at its final spot; a transform makes it start from the page element.
        const fromRect = (src, dst) =>
            `translate(${src.left - dst.left}px, ${src.top - dst.top}px) scale(${src.width / dst.width}, ${src.height / dst.height})`;

        const largestSrc = (img) => {
            const set = (img.getAttribute("srcset") || "").split(",").map((s) => s.trim().split(/\s+/));
            const best = set.filter((p) => p[1]).sort((a, b) => parseInt(b[1]) - parseInt(a[1]))[0];
            return best ? new URL(best[0], location.href).href : img.currentSrc || img.src;
        };

        // Zoomed: the picture is scaled by k and slid so it always covers the screen. The pointer's
        // position (with an EDGE margin) says which part is shown: left margin = picture's left edge, etc.
        let k = 1;
        let fx = 0.5;
        let fy = 0.5;
        const pan = (x, y) => {
            if (!current) return;
            fx = Math.min(1, Math.max(0, (x / innerWidth - EDGE) / (1 - 2 * EDGE)));
            fy = Math.min(1, Math.max(0, (y / innerHeight - EDGE) / (1 - 2 * EDGE)));
            if (zoomed) applyZoom();
        };
        const applyZoom = () => {
            const s = stage.getBoundingClientRect();
            const w = s.width * k;
            const h = s.height * k;
            const left = w > innerWidth ? fx * (innerWidth - w) : (innerWidth - w) / 2;
            const top = h > innerHeight ? fy * (innerHeight - h) : (innerHeight - h) / 2;
            current.el.style.transform = `translate(${left - s.left}px, ${top - s.top}px) scale(${k})`;
        };
        const zoomIn = (x, y) => {
            const el = current.el;
            const natural = el.naturalWidth || el.videoWidth || 0;
            k = Math.min(4, Math.max(2, natural / stage.clientWidth || 2.5));
            zoomed = true;
            box.classList.add("is-zoomed");
            pan(x, y);
            applyZoom();
            setTimeout(() => zoomed && box.classList.add("is-panning"), 300); // after the zoom-in, follow the pointer tightly
        };
        const zoomOut = () => {
            zoomed = false;
            box.classList.remove("is-zoomed", "is-panning");
            if (current) current.el.style.transform = "";
        };

        const open = (t) => {
            opener = document.activeElement;
            const src = t.frame.getBoundingClientRect();
            const isVideo = t.media.tagName === "VIDEO";
            const el = document.createElement(isVideo ? "video" : "img");
            if (isVideo) {
                Object.assign(el, { muted: true, loop: true, playsInline: true, autoplay: true, poster: t.media.poster });
                el.src = t.media.currentSrc || t.media.querySelector("source").src;
                el.currentTime = t.media.currentTime || 0;
                el.setAttribute("aria-label", t.media.getAttribute("aria-label") || "Gameplay video");
            } else {
                el.src = t.media.currentSrc || t.media.src; // already loaded: shows instantly
                el.alt = t.media.alt;
                const hi = t.full || largestSrc(t.media);
                if (hi && hi !== el.src) {
                    const pre = new Image();
                    pre.onload = () => current && current.el === el && (el.src = hi);
                    pre.src = hi;
                }
            }
            stage.replaceChildren(el);
            current = { ...t, el };
            const ratio = (t.media.naturalWidth || t.media.videoWidth || src.width) / (t.media.naturalHeight || t.media.videoHeight || src.height);
            const dst = fitRect(ratio);
            place(dst);
            stage.style.transition = "none";
            stage.style.transform = fromRect(src, dst);
            root.classList.add("zoom-open");
            box.classList.add("is-open");
            stage.getBoundingClientRect(); // commit the start position before animating
            stage.style.transition = "";
            stage.style.transform = "";
            closeBtn.focus({ preventScroll: true });
        };

        const close = () => {
            if (!current) return;
            zoomOut();
            const src = current.frame.getBoundingClientRect();
            const onScreen = src.bottom > 0 && src.top < innerHeight;
            if (onScreen) stage.style.transform = fromRect(src, stage.getBoundingClientRect());
            box.classList.remove("is-open");
            root.classList.remove("zoom-open");
            const done = current;
            current = null;
            setTimeout(() => {
                if (!current) {
                    stage.replaceChildren();
                    stage.style.transform = "";
                }
            }, 400);
            if (opener && opener !== document.body) opener.focus({ preventScroll: true });
            return done;
        };

        for (const t of targets) {
            t.trigger.addEventListener("click", (e) => {
                if (e.target.closest(".video-toggle") || e.metaKey || e.ctrlKey || e.shiftKey) return;
                e.preventDefault();
                open(t);
            });
            if (t.trigger === t.frame) {
                t.frame.addEventListener("keydown", (e) => {
                    if ((e.key === "Enter" || e.key === " ") && !e.target.closest(".video-toggle")) {
                        e.preventDefault();
                        open(t);
                    }
                });
            }
        }
        stage.addEventListener("click", (e) => {
            e.stopPropagation();
            zoomed ? zoomOut() : zoomIn(e.clientX, e.clientY);
        });
        box.addEventListener("click", (e) => {
            if (e.target === box) close();
        });
        closeBtn.addEventListener("click", close);
        box.addEventListener("pointermove", (e) => zoomed && pan(e.clientX, e.clientY));
        box.addEventListener(
            "touchmove",
            (e) => {
                if (!zoomed) return;
                e.preventDefault();
                pan(e.touches[0].clientX, e.touches[0].clientY);
            },
            { passive: false },
        );
        document.addEventListener("keydown", (e) => {
            if (!current) return;
            if (e.key === "Escape") {
                e.preventDefault();
                close();
            } else if (e.key === "Tab") {
                e.preventDefault(); // keep focus inside the viewer
                closeBtn.focus();
            }
        });
        addEventListener("resize", () => {
            if (!current) return;
            const el = current.el;
            place(fitRect((el.naturalWidth || el.videoWidth || 16) / (el.naturalHeight || el.videoHeight || 9)));
        });
    }
})();
