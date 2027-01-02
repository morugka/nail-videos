export const LACQUER = "#d4062a";

// Wet nail-polish look: a highlight running along the edge of the letters
export const LacquerDefs: React.FC = () => (
  <svg width="0" height="0" style={{ position: "absolute" }}>
    <filter
      id="lacquer"
      x="-10%"
      y="-20%"
      width="120%"
      height="140%"
      colorInterpolationFilters="sRGB"
    >
      <feGaussianBlur in="SourceAlpha" stdDeviation="5" result="bump" />
      <feSpecularLighting
        in="bump"
        surfaceScale="7"
        specularConstant="0.95"
        specularExponent="28"
        lightingColor="#ffffff"
        result="shine"
      >
        <feDistantLight azimuth="235" elevation="48" />
      </feSpecularLighting>
      <feComposite
        in="shine"
        in2="SourceAlpha"
        operator="in"
        result="shineIn"
      />
      <feComposite
        in="SourceGraphic"
        in2="shineIn"
        operator="arithmetic"
        k1="0"
        k2="1"
        k3="0.8"
        k4="0"
      />
    </filter>
  </svg>
);

// A word painted left to right, as with a polish brush
export const Lacquer: React.FC<{
  text: string;
  progress: number;
  size: number;
}> = ({ text, progress, size }) => {
  const edge = progress * 125;
  const mask = `linear-gradient(100deg, #000 ${edge - 20}%, transparent ${edge}%)`;
  return (
    <div
      style={{
        display: "inline-block",
        padding: "0 40px 0 20px",
        marginLeft: -20,
        maskImage: mask,
      }}
    >
      <div
        style={{
          fontFamily: "Caveat",
          fontWeight: 700,
          fontSize: size,
          lineHeight: 0.95,
          color: LACQUER,
          WebkitTextStroke: `${size * 0.035}px ${LACQUER}`,
          filter: "url(#lacquer)",
          whiteSpace: "nowrap",
        }}
      >
        {text}
      </div>
    </div>
  );
};
