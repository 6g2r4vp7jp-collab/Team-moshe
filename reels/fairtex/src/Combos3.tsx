// Generated from tools/combos_v3.json: full continuous combinations only (guard to guard), real speed, cuts only between combos.
import { Video } from "@remotion/media";
import { AbsoluteFill, Series, staticFile } from "remotion";

export const COMBOS3_TOTAL = 1123;

export const Combos3: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: "black" }}>
    <Series>
      <Series.Sequence name="00 fast punches + duck under the pad, body shots (opener)" durationInFrames={97}>
        <Video name="2558 @113.93s" src={staticFile("combos3/c00.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="01 kick, punches, kick, kick" durationInFrames={183}>
        <Video name="2559 @57.31s" src={staticFile("combos3/c01.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="02 punches > knee" durationInFrames={100}>
        <Video name="2560 @30.44s" src={staticFile("combos3/c02.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="03 long punch series" durationInFrames={134}>
        <Video name="2558 @150.0s" src={staticFile("combos3/c03.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="04 knee + punches" durationInFrames={91}>
        <Video name="2559 @190.84s" src={staticFile("combos3/c04.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="05 hooks to head and body" durationInFrames={96}>
        <Video name="2562 @61.03s" src={staticFile("combos3/c05.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="06 knee/kick + punches" durationInFrames={80}>
        <Video name="2560 @25.54s" src={staticFile("combos3/c06.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="07 punch series" durationInFrames={113}>
        <Video name="2558 @122.78s" src={staticFile("combos3/c07.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="08 punch series" durationInFrames={93}>
        <Video name="2558 @138.14s" src={staticFile("combos3/c08.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="09 punches > kick/knee (finale)" durationInFrames={136}>
        <Video name="2562 @139.4s" src={staticFile("combos3/c09.mp4")} objectFit="cover" />
      </Series.Sequence>
    </Series>
  </AbsoluteFill>
);
