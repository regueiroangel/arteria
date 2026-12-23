import React from "react";
import { AbsoluteFill, Composition, Easing, continueRender, delayRender, interpolate, registerRoot, staticFile, useCurrentFrame } from "remotion";

const wait = delayRender("font");
new FontFace("Display", `url(${staticFile("display.ttf")})`).load().then((f) => { document.fonts.add(f); continueRender(wait); });
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" };
const io = Easing.inOut(Easing.cubic);

const Scene = () => {
  const t = useCurrentFrame() / 60;
  const x = interpolate(t, [0, 1.5, 3.5, 5], [700, 0, 0, -200], { ...clamp, easing: io });
  const n = interpolate(t, [0.5, 4.5], [0, 300], clamp);
  const bar = interpolate(t, [0.5, 4.5], [40, 1700], clamp);
  return (
    <AbsoluteFill style={{ background: "#f4ebdf", fontFamily: "Display" }}>
      <div style={{ position: "absolute", left: 110, top: 88, fontSize: 120, color: "#140a0c", lineHeight: 1.2, whiteSpace: "pre" }}>
        {"The same five seconds".split(" ").map((w, i) => {
          const p = interpolate(t - i * 0.08, [0, 0.5], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
          return <span key={i} style={{ display: "inline-block", opacity: p, transform: `translateY(${(1 - p) * 60}px)` }}>{w + " "}</span>;
        })}
      </div>
      <div style={{ position: "absolute", left: 855, top: 295, width: 950, height: 530, borderRadius: 24, background: "#e3142b", boxShadow: "0 24px 60px #140a0c40", transform: `translateX(${x}px)` }}>
        <div style={{ position: "absolute", left: 75, top: 144, fontSize: 110, lineHeight: 1.1, color: "#f4ebdf", whiteSpace: "pre" }}>{"An AI made\nthis video."}</div>
      </div>
      <div style={{ position: "absolute", left: 110, top: 404, fontSize: 260, lineHeight: 1.2, color: "#e3142b", fontVariantNumeric: "tabular-nums" }}>{n.toFixed(0)}</div>
      <div style={{ position: "absolute", left: 110, top: 940, width: 1700, height: 40, borderRadius: 20, background: "#dcd2c6" }} />
      <div style={{ position: "absolute", left: 110, top: 940, width: bar, height: 40, borderRadius: 20, background: "#e3142b" }} />
    </AbsoluteFill>
  );
};

registerRoot(() => <Composition id="scene" component={Scene} width={1920} height={1080} fps={60} durationInFrames={300} />);
