import { Composition } from "remotion";
import { Combos, COMBOS_TOTAL } from "./Combos";
import { Reel, TOTAL } from "./Reel";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="BlinkReel" component={Reel} durationInFrames={TOTAL} fps={30} width={1080} height={1920} />
    <Composition id="CombosReel" component={Combos} durationInFrames={COMBOS_TOTAL} fps={30} width={1080} height={1920} />
  </>
);
