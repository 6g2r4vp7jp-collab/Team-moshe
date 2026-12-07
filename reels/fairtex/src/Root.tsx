import { Composition } from "remotion";
import { Reel, TOTAL } from "./Reel";

export const RemotionRoot: React.FC = () => (
  <Composition id="BlinkReel" component={Reel} durationInFrames={TOTAL} fps={30} width={1080} height={1920} />
);
