import { Composition } from "remotion";
import { Combos, COMBOS_TOTAL } from "./Combos";
import { Combos2, COMBOS2_TOTAL } from "./Combos2";
import { Combos3, COMBOS3_TOTAL } from "./Combos3";
import { Combos4, COMBOS4_TOTAL } from "./Combos4";
import { Combos5, COMBOS5_TOTAL } from "./Combos5";
import { Combos6, COMBOS6_TOTAL } from "./Combos6";
import { Combos7, COMBOS7_TOTAL } from "./Combos7";
import { Combos8, COMBOS8_TOTAL } from "./Combos8";
import { Combos9, COMBOS9_TOTAL } from "./Combos9";
import { Combos10, COMBOS10_TOTAL } from "./Combos10";
import { Combos11, COMBOS11_TOTAL } from "./Combos11";
import { Combos12, COMBOS12_TOTAL } from "./Combos12";
import { Combos13, COMBOS13_TOTAL } from "./Combos13";
import { Combos14, COMBOS14_TOTAL } from "./Combos14";
import { Combos15, COMBOS15_TOTAL } from "./Combos15";
import { Combos17, COMBOS17_TOTAL } from "./Combos17";
import { Combos18, COMBOS18_TOTAL } from "./Combos18";
import { Combos19, COMBOS19_TOTAL } from "./Combos19";
import { Combos20, COMBOS20_TOTAL } from "./Combos20";
import { Combos21, COMBOS21_TOTAL } from "./Combos21";
import { Reel, TOTAL } from "./Reel";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="BlinkReel" component={Reel} durationInFrames={TOTAL} fps={30} width={1080} height={1920} />
    <Composition id="CombosReel" component={Combos} durationInFrames={COMBOS_TOTAL} fps={30} width={1080} height={1920} />
    <Composition id="CombosReel2" component={Combos2} durationInFrames={COMBOS2_TOTAL} fps={30} width={1080} height={1920} />
    <Composition id="CombosReel3" component={Combos3} durationInFrames={COMBOS3_TOTAL} fps={30} width={1080} height={1920} />
    <Composition id="CombosReel4" component={Combos4} durationInFrames={COMBOS4_TOTAL} fps={30} width={1080} height={1920} />
    <Composition id="CombosReel5" component={Combos5} durationInFrames={COMBOS5_TOTAL} fps={30} width={1080} height={1920} />
    <Composition id="CombosReel6" component={Combos6} durationInFrames={COMBOS6_TOTAL} fps={30} width={1080} height={1920} />
    <Composition id="CombosReel7" component={Combos7} durationInFrames={COMBOS7_TOTAL} fps={30} width={1080} height={1920} />
    <Composition id="CombosReel8" component={Combos8} durationInFrames={COMBOS8_TOTAL} fps={30} width={1080} height={1920} />
    <Composition id="CombosReel9" component={Combos9} durationInFrames={COMBOS9_TOTAL} fps={30} width={1080} height={1920} />
    <Composition id="CombosReel10" component={Combos10} durationInFrames={COMBOS10_TOTAL} fps={30} width={1080} height={1920} />
    <Composition id="CombosReel11" component={Combos11} durationInFrames={COMBOS11_TOTAL} fps={30} width={1080} height={1920} />
    <Composition id="CombosReel12" component={Combos12} durationInFrames={COMBOS12_TOTAL} fps={30} width={1080} height={1920} />
    <Composition id="CombosReel13" component={Combos13} durationInFrames={COMBOS13_TOTAL} fps={30} width={1080} height={1920} />
    <Composition id="CombosReel14" component={Combos14} durationInFrames={COMBOS14_TOTAL} fps={30} width={1080} height={1920} />
    <Composition id="CombosReel15" component={Combos15} durationInFrames={COMBOS15_TOTAL} fps={30} width={1080} height={1920} />
    <Composition id="CombosReel17" component={Combos17} durationInFrames={COMBOS17_TOTAL} fps={30} width={1080} height={1920} />
    <Composition id="CombosReel18" component={Combos18} durationInFrames={COMBOS18_TOTAL} fps={30} width={1080} height={1920} />
    <Composition id="CombosReel19" component={Combos19} durationInFrames={COMBOS19_TOTAL} fps={30} width={1080} height={1920} />
    <Composition id="CombosReel20" component={Combos20} durationInFrames={COMBOS20_TOTAL} fps={30} width={1080} height={1920} />
    <Composition id="CombosReel21" component={Combos21} durationInFrames={COMBOS21_TOTAL} fps={30} width={1080} height={1920} />
  </>
);
