// Generated from tools/combos_v5.json: only dense sequences (no gap >0.45s between strikes), checked at 20fps;
// whole combination first strike to last, real speed, cuts only before/after each combination.
import { Video } from "@remotion/media";
import { AbsoluteFill, Series, staticFile } from "remotion";

export const COMBOS5_TOTAL = 535;

export const Combos5: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: "black" }}>
    <Series>
      <Series.Sequence name="00 8 punches, no pause (opener)" durationInFrames={65}>
        <Video name="2562 @138.4s" src={staticFile("combos5/c00.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="01 step-in punch burst" durationInFrames={21}>
        <Video name="2559 @126.75s" src={staticFile("combos5/c01.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="02 punches + duck, body shots" durationInFrames={18}>
        <Video name="2558 @115.9s" src={staticFile("combos5/c02.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="03 punch burst" durationInFrames={32}>
        <Video name="2562 @165.0s" src={staticFile("combos5/c03.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="04 punch combo" durationInFrames={41}>
        <Video name="2558 @151.55s" src={staticFile("combos5/c04.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="05 punches into close range" durationInFrames={33}>
        <Video name="2559 @186.65s" src={staticFile("combos5/c05.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="06 body hook + punches" durationInFrames={45}>
        <Video name="2558 @108.62s" src={staticFile("combos5/c06.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="07 punch burst" durationInFrames={30}>
        <Video name="2562 @27.0s" src={staticFile("combos5/c07.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="08 punch burst" durationInFrames={29}>
        <Video name="2561 @60.5s" src={staticFile("combos5/c08.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="09 punch combo" durationInFrames={47}>
        <Video name="2561 @50.5s" src={staticFile("combos5/c09.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="10 close punches" durationInFrames={30}>
        <Video name="2562 @31.35s" src={staticFile("combos5/c10.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="11 high kick, punches, knee, flurry (finale)" durationInFrames={144}>
        <Video name="2559 @189.15s" src={staticFile("combos5/c11.mp4")} objectFit="cover" />
      </Series.Sequence>
    </Series>
  </AbsoluteFill>
);
