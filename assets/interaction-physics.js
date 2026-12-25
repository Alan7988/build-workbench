/* Small, dependency-free 1D spring. Each coordinate or progress value owns its state.
   Load as a local classic script (WorkbenchMotion) or require() in a CommonJS test.
   Units: seconds, radians per second, and velocity in value units per second.
   Example: const x = WorkbenchMotion.spring(0); x.step(1, elapsedSeconds);
   Keep input and committed values outside this module. Skip animation in reduced motion.
   MIT, see the build-workbench LICENSE. */
(function (root, factory) {
  'use strict';
  const api = factory();
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.WorkbenchMotion = api;
})(typeof globalThis === 'object' ? globalThis : this, function () {
  'use strict';
  function finite(x) {
    if (!Number.isFinite(x)) throw new TypeError('Expected a finite number');
    return x;
  }
  function spring(start = 0, { omega = 26, damping = 0.76, epsilon = 0.002 } = {}) {
    if (finite(omega) <= 0 || finite(damping) <= 0 || damping > 1 || finite(epsilon) <= 0)
      throw new RangeError('omega, damping and epsilon must be positive; damping <= 1');
    let x = finite(start), v = 0;
    const a = omega * damping, b = omega * Math.sqrt(1 - damping * damping);
    return {
      get value() { return x; },
      get velocity() { return v; },
      reset(value, velocity = 0) {
        finite(value); finite(velocity);
        x = value; v = velocity;
        return x;
      },
      settled(target) {
        return Math.abs(x - finite(target)) <= epsilon && Math.abs(v) <= epsilon * omega;
      },
      step(target, seconds) {
        finite(target); finite(seconds);
        if (seconds <= 0) return x;
        // No elapsed time backlog when returning to a suspended view.
        if (seconds > 0.25) { x = target; v = 0; return x; }
        // Exact mass-spring-damper solution with fixed target for this interval.
        // b = 0 is the critical limit of sin(b*t)/b.
        const y = x - target, decay = Math.exp(-a * seconds);
        const c = Math.cos(b * seconds), s = b ? Math.sin(b * seconds) / b : seconds;
        x = target + decay * (y * c + (v + a * y) * s);
        v = decay * (v * c - (a * v + omega * omega * y) * s);
        if (Math.abs(x - target) <= epsilon && Math.abs(v) <= epsilon * omega) {
          x = target; v = 0;
        }
        return x;
      }
    };
  }
  // Optional rectangular snap zones. Pass only visible and allowed targets.
  // A direct hit wins. Near an edge, keep the current zone a few pixels longer.
  // On an invalid release the caller restores the old value. Never commit a spring coordinate.
  function magnet(x, y, zones, active = null, radius = 6, hold = 3) {
    finite(x); finite(y);
    if (finite(radius) < 0 || finite(hold) < 0) throw new RangeError('Negative snap distance');
    let best = null, score = Infinity;
    for (const z of zones) {
      const dx = Math.max(z.left - x, 0, x - z.right);
      const dy = Math.max(z.top - y, 0, y - z.bottom);
      const d = Math.hypot(dx, dy);
      if (d === 0) return z;
      const cost = d - (z.key === active ? hold : 0);
      if (cost <= radius && cost < score) { score = cost; best = z; }
    }
    return best;
  }
  // Give one decorative detail a short turn in the foreground, followed by stillness.
  // Use CSS on .ambient-run descendants. No animation frames run between cues.
  function idleCue(root, { enabled = true, busy = () => false, wait = 4200,
                           duration = 3800, rest = 3800, onChange = () => {} } = {}) {
    const doc = root.ownerDocument, win = doc.defaultView;
    const media = win.matchMedia('(prefers-reduced-motion: reduce)');
    const down = new Set(), keys = new Set(), off = [];
    let timer = 0, closed = false;
    function allowed() {
      return enabled && !closed && !doc.hidden && !media.matches && !down.size && !keys.size;
    }
    function stop() {
      win.clearTimeout(timer);
      timer = 0;
      root.classList.remove('ambient-run');
    }
    function later(delay) {
      stop();
      if (!allowed()) return;
      timer = win.setTimeout(() => {
        if (!allowed() || !root.isConnected || busy() || doc.querySelector('dialog[open]')) return;
        const el = doc.activeElement;
        if (el && (el.isContentEditable || el.matches('input, textarea, select, [role="textbox"]'))) return;
        root.classList.add('ambient-run');
        timer = win.setTimeout(() => later(rest), duration);
      }, delay);
    }
    function changed() {
      onChange(enabled && !media.matches, media.matches);
      later(220);
    }
    function activity(e) {
      if (e.type === 'pointerdown') down.add(e.pointerId);
      if (e.type === 'pointerup' || e.type === 'pointercancel') down.delete(e.pointerId);
      if (e.type === 'keydown') keys.add(e.code || e.key);
      if (e.type === 'keyup') keys.delete(e.code || e.key);
      later(wait);
    }
    function reset(e) {
      down.clear();
      keys.clear();
      if (e.type === 'pagehide') stop();
      else later(e.type === 'blur' ? wait : 260);
    }
    function watch(src, type, fn) {
      src.addEventListener(type, fn, { capture: true, passive: true });
      off.push(() => src.removeEventListener(type, fn, true));
    }
    for (const t of ['pointerdown','pointerup','pointercancel','keydown','keyup',
                     'wheel','scroll','input','focusin','focusout','close']) watch(doc, t, activity);
    for (const t of ['blur','pagehide','pageshow']) watch(win, t, reset);
    watch(doc, 'visibilitychange', reset);
    watch(media, 'change', changed);
    changed();
    return {
      get enabled() { return enabled; },
      set(value) { enabled = Boolean(value); changed(); },
      interrupt() { later(wait); },
      destroy() {
        closed = true;
        stop();
        for (const remove of off) remove();
        off.length = 0;
      }
    };
  }
  return Object.freeze({ spring, magnet, idleCue });
});
