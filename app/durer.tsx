// Decorative art traced from Albrecht Dürer's six knot woodcuts (files in
// public/art/durer). Both pieces are drawn with a CSS mask so they take the
// palette's ornament color, and both are static and hidden from assistive
// technology.

const KNOTS = ["1-heart", "3-medallion", "4-circles", "6-systems", "2-tablet", "5-shield"] as const;
export type Knot = (typeof KNOTS)[number];

/** A different knot for each index, for pages generated from a list. */
export const knotFor = (index: number): Knot => KNOTS[index % KNOTS.length];

/** The circular knot. Its parent needs `ed-roundel-host`, which keeps the
    roundel behind the parent's content. */
export function Roundel({ knot, place }: { knot: Knot; place: string }) {
  return (
    <span
      aria-hidden="true"
      className={`ed-roundel ed-roundel-${place}`}
      style={{ "--knot": `url(/art/durer/durer-knot-${knot}-roundel.svg)` } as React.CSSProperties}
    />
  );
}

type Corner = "tl" | "tr" | "bl" | "br";

/** A diagonal pair, top left and bottom right, around a block of content.
    Put it inside the block, which needs the `ed-diag` class. */
export function DiagonalFlourishes({ knot }: { knot: Knot }) {
  return (
    <>
      <Flourish knot={knot} corner="tl" place="diag" />
      <Flourish knot={knot} corner="br" place="diag" />
    </>
  );
}

/** A corner flourish: a knot-filled leaf with vine scrolls. The traced art
    is a top-left corner; the other corners are mirror images of it. */
export function Flourish({ knot, corner = "tl", place }: { knot: Knot; corner?: Corner; place: string }) {
  return (
    <span
      aria-hidden="true"
      className={`ed-flourish ed-flourish-${corner} ed-flourish-${place}`}
      style={{ "--knot": `url(/art/durer/durer-knot-${knot}-corner.svg)` } as React.CSSProperties}
    />
  );
}
