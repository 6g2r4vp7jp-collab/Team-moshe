import { Audio, Video } from "@remotion/media";
import { loadFont } from "@remotion/fonts";
import { AbsoluteFill, Easing, interpolate, Sequence, Series, staticFile, useCurrentFrame } from "remotion";

const FONT = "Heebo";
loadFont({ family: FONT, url: staticFile("fonts/heebo-hebrew.woff2"), weight: "300 900", unicodeRange: "U+0307-0308, U+0590-05FF, U+200C-2010, U+20AA, U+25CC, U+FB1D-FB4F" });
loadFont({ family: FONT, url: staticFile("fonts/heebo-latin.woff2"), weight: "300 900", unicodeRange: "U+0000-00FF, U+2000-206F" });
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

// Frame lengths of each segment (30fps). Replay = 0.575s of 120fps footage shown frame-by-frame (0.25x).
export const SEG = { opener: 29, replay: 70, combo0: 80, combo1: 68, combo2: 68, combo3: 63, combo4: 57, bridge: 10 };
export const TOTAL = Object.values(SEG).reduce((a, b) => a + b, 0);
// Replay frames where a strike visibly lands on a pad (checked frame by frame on the 120fps source).
const HITS = [20, 34];

const Question: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{ justifyContent: "flex-start", alignItems: "center", paddingTop: 250 }}>
      <div
        dir="rtl"
        lang="he"
        style={{
          fontFamily: FONT,
          fontWeight: 900,
          fontSize: 84,
          color: "white",
          textShadow: "0 4px 22px rgba(0,0,0,0.75), 0 2px 4px rgba(0,0,0,0.6)",
          opacity: interpolate(frame, [0, 3], [0, 1], clamp),
        }}
      >
        כמה מכות ספרתם?
      </div>
    </AbsoluteFill>
  );
};

// Small counter that ticks on every visible impact during the replay.
const Counter: React.FC = () => {
  const frame = useCurrentFrame();
  const n = HITS.filter((h) => frame >= h).length;
  const last = HITS.filter((h) => frame >= h).pop() ?? -100;
  return (
    <AbsoluteFill style={{ justifyContent: "flex-start", alignItems: "center", paddingTop: 380 }}>
      <div
        style={{
          fontFamily: FONT,
          fontWeight: 800,
          fontSize: 64,
          color: "#111",
          background: "rgba(255,255,255,0.92)",
          width: 112,
          height: 112,
          borderRadius: 999,
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          opacity: n === 0 ? 0 : 1,
          scale: interpolate(frame - last, [0, 3, 8], [1.25, 1.08, 1], { ...clamp, easing: Easing.out(Easing.quad) }),
        }}
      >
        {n}
      </div>
    </AbsoluteFill>
  );
};

const Clip: React.FC<{ name: string; src: string }> = ({ name, src }) => (
  <Video name={name} src={staticFile(`clips/${src}.mp4`)} objectFit="cover" />
);

export const Reel: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: "black" }}>
    <Series>
      <Series.Sequence name="Opener - real time" durationInFrames={SEG.opener}>
        <Clip name="opener" src="opener" />
      </Series.Sequence>
      <Series.Sequence name="Replay 0.25x + counter" durationInFrames={SEG.replay}>
        <Clip name="replay" src="replay" />
        <Audio name="replay impacts" src={staticFile("clips/replay_hits.wav")} />
        <Counter />
      </Series.Sequence>
      <Series.Sequence name="Kick + punches" durationInFrames={SEG.combo0}>
        <Clip name="combo0" src="combo0" />
      </Series.Sequence>
      <Series.Sequence name="Punches > knee" durationInFrames={SEG.combo1}>
        <Clip name="combo1" src="combo1" />
      </Series.Sequence>
      <Series.Sequence name="Close hooks/uppercuts > knee" durationInFrames={SEG.combo2}>
        <Clip name="combo2" src="combo2" />
      </Series.Sequence>
      <Series.Sequence name="Punch combo" durationInFrames={SEG.combo3}>
        <Clip name="combo3" src="combo3" />
      </Series.Sequence>
      <Series.Sequence name="Kicks" durationInFrames={SEG.combo4}>
        <Clip name="combo4" src="combo4" />
      </Series.Sequence>
      <Series.Sequence name="Loop bridge (same shot as opener)" durationInFrames={SEG.bridge}>
        <Clip name="bridge" src="bridge" />
      </Series.Sequence>
    </Series>
    <Sequence name="Question caption" durationInFrames={SEG.opener + SEG.replay}>
      <Question />
    </Sequence>
  </AbsoluteFill>
);
