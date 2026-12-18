// Ornamental frame for the home hero. Each corner is the same vine, drawn as
// a git graph: a trunk that follows the frame edge, and one branch that
// splits off, collects commits and leaves, and merges back in.
// The four corners are mirrored copies, positioned in editorial.css.

const corners = ["tl", "tr", "bl", "br"] as const;

function Corner({ at }: { at: (typeof corners)[number] }) {
  return (
    <svg className={`ed-vine ed-vine-${at}`} viewBox="0 0 160 160" aria-hidden="true">
      <g fill="none" stroke="currentColor" strokeLinecap="round">
        {/* trunk, overlapping the frame's own border */}
        <path d="M8 160V28Q8 8 28 8H160" strokeWidth="1.5" />
        {/* branch: forks off the left edge, merges into the top edge */}
        <path d="M8 132C8 116 30 118 30 100V50Q30 30 50 30H96C114 30 112 8 132 8" strokeWidth="1.25" />
        {/* short feature branch off the branch */}
        <path d="M30 84C30 72 50 74 50 62V58" strokeWidth="1" />
      </g>
      <g fill="currentColor">
        {/* commits */}
        <circle cx="8" cy="148" r="2.5" />
        <circle cx="30" cy="100" r="3" />
        <circle cx="30" cy="66" r="3" />
        <circle cx="50" cy="58" r="2.5" />
        <circle cx="74" cy="30" r="3" />
        <circle cx="148" cy="8" r="2.5" />
        {/* leaves */}
        <path d="M30 100Q42 96 46 86Q34 88 30 100Z" />
        <path d="M74 30Q70 42 60 46Q62 34 74 30Z" />
        <path d="M50 58Q60 50 68 52Q60 60 50 58Z" />
        {/* the corner jewel: a four-point star where the trunk turns */}
        <path d="M14 14L16.5 9.5 14 5 18.5 7.5 23 5 20.5 9.5 23 14 18.5 11.5Z" />
      </g>
    </svg>
  );
}

export function VineFrame() {
  return (
    <div className="ed-frame" aria-hidden="true">
      {corners.map((at) => (
        <Corner key={at} at={at} />
      ))}
    </div>
  );
}
