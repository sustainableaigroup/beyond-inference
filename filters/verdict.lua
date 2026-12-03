-- Verdict badges for the assessment tables.
-- In the source, verdict words are marked as [Credible]{.v-yes}, [Partial]{.v-partial}
-- or [Not estimable]{.v-no}. HTML keeps the span (styled in styles.scss); Typst gets a
-- colored round badge followed by the word.
local STYLES = {
  ["v-yes"]     = { icon = "✓", color = "2B6572" },
  ["v-partial"] = { icon = "∼", color = "88A0A6" },
  ["v-no"]      = { icon = "✕", color = "B8663B" },
}

function Span(el)
  for cls, st in pairs(STYLES) do
    if el.classes:includes(cls) then
      if FORMAT:match("typst") then
        local word = pandoc.utils.stringify(el)
        return pandoc.RawInline("typst", string.format(
          '#box[#box(baseline: 12%%, fill: rgb("#%s"), radius: 50%%, width: 0.9em, height: 0.9em)[#align(center + horizon)[#text(fill: white, size: 0.62em, weight: "bold", font: "DejaVu Sans", top-edge: "x-height", bottom-edge: "baseline")[%s]]]#h(0.25em)#text(fill: rgb("#%s"), weight: "semibold")[%s]]',
          st.color, st.icon, st.color, word))
      end
      return el
    end
  end
end
