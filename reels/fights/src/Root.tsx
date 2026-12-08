import { Composition } from "remotion";
import { Highlight, HIGHLIGHT_TOTAL } from "./Highlight";

export const RemotionRoot: React.FC = () => (
  <Composition id="FightHighlight" component={Highlight} durationInFrames={HIGHLIGHT_TOTAL} fps={30} width={1920} height={1080} />
);
