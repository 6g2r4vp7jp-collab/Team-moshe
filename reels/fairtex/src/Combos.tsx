// Generated from tools/combos.json: fast, clean combinations in real time, hard cuts, original pad sound.
import { Video } from "@remotion/media";
import { AbsoluteFill, Series, staticFile } from "remotion";

export const COMBOS_TOTAL = 662;

export const Combos: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: "black" }}>
    <Series>
      <Series.Sequence name="00 fast body shots under the pad swing" durationInFrames={33}>
        <Video name="2558 @115.62s" src={staticFile("combos/c00.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="01 kick + punches" durationInFrames={78}>
        <Video name="2559 @60.59s" src={staticFile("combos/c01.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="02 knee + punches" durationInFrames={63}>
        <Video name="2560 @25.9s" src={staticFile("combos/c02.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="03 punch combo" durationInFrames={47}>
        <Video name="2558 @88.97s" src={staticFile("combos/c03.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="04 punches > knee" durationInFrames={65}>
        <Video name="2560 @104.5s" src={staticFile("combos/c04.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="05 punch combo" durationInFrames={72}>
        <Video name="2561 @18.46s" src={staticFile("combos/c05.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="06 close hooks/uppercuts > knee" durationInFrames={70}>
        <Video name="2558 @46.1s" src={staticFile("combos/c06.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="07 kick + punches" durationInFrames={59}>
        <Video name="2560 @17.04s" src={staticFile("combos/c07.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="08 punch combo" durationInFrames={55}>
        <Video name="2562 @61.28s" src={staticFile("combos/c08.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="09 punch combo" durationInFrames={67}>
        <Video name="2558 @124.12s" src={staticFile("combos/c09.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="10 kicks (finisher)" durationInFrames={53}>
        <Video name="2561 @127.72s" src={staticFile("combos/c10.mp4")} objectFit="cover" />
      </Series.Sequence>
    </Series>
  </AbsoluteFill>
);
