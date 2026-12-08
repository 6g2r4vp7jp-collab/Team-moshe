// Generated from tools/combos_v13.json: v12 with clips 1, 5 and 9 replaced (user review).
import { Video } from "@remotion/media";
import { AbsoluteFill, Series, staticFile } from "remotion";

export const COMBOS13_TOTAL = 549;

export const Combos13: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: "black" }}>
    <Series>
      <Series.Sequence name="00 knee + punches, loud (opener)" durationInFrames={60}>
        <Video name="2560 @104.54s" src={staticFile("combos13/c00.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="01 close hooks/uppercuts > knee" durationInFrames={92}>
        <Video name="2558 @45.28s" src={staticFile("combos13/c01.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="02 4 strikes @6.38/s" durationInFrames={33}>
        <Video name="2562 @26.9s" src={staticFile("combos13/c02.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="03 3 strikes @6.78/s" durationInFrames={27}>
        <Video name="2558 @138.44s" src={staticFile("combos13/c03.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="04 8 punches no pause" durationInFrames={63}>
        <Video name="2562 @138.29s" src={staticFile("combos13/c04.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="05 3 strikes @5.48/s" durationInFrames={29}>
        <Video name="2559 @122.79s" src={staticFile("combos13/c05.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="06 5 strikes @6.35/s" durationInFrames={37}>
        <Video name="2561 @60.27s" src={staticFile("combos13/c06.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="07 3 strikes @4.55/s" durationInFrames={31}>
        <Video name="2562 @88.82s" src={staticFile("combos13/c07.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="08 knee + fast punches" durationInFrames={62}>
        <Video name="2560 @25.84s" src={staticFile("combos13/c08.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="09 3 strikes @3.92/s" durationInFrames={34}>
        <Video name="2558 @95.33s" src={staticFile("combos13/c09.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="10 knee + punch flurry (finale)" durationInFrames={81}>
        <Video name="2559 @190.85s" src={staticFile("combos13/c10.mp4")} objectFit="cover" />
      </Series.Sequence>
    </Series>
  </AbsoluteFill>
);
