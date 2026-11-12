---
layout: default
outline: 66
tag: 'Close Part 2'
clicks: 5
---

# Back on the map

<div class="mt-4">
<Loops :lit="$clicks >= 1 ? ['inner'] : []" :on="['outer']">
  <g v-click="2">
   <g :class="{ 'dg-dim': $clicks >= 5 }">
    <path d="M170 64 L200 112" style="stroke: #543edc; stroke-width: 1.5; stroke-dasharray: 3 3" />
    <rect x="40" y="26" width="200" height="38" rx="19" style="fill: #f3f1fd; stroke: #543edc; stroke-width: 2" />
    <text x="140" y="51" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #543edc">decisions on the desk</text>
   </g>
  </g>
  <g v-click="3">
   <g :class="{ 'dg-dim': $clicks >= 5 }">
    <path d="M367 64 V104" style="stroke: #543edc; stroke-width: 1.5; stroke-dasharray: 3 3" />
    <rect x="255" y="26" width="224" height="38" rx="19" style="fill: #f3f1fd; stroke: #543edc; stroke-width: 2" />
    <text x="367" y="51" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #543edc">a check it didn't write</text>
   </g>
  </g>
  <g v-click="4">
   <g :class="{ 'dg-dim': $clicks >= 5 }">
    <path d="M540 64 L470 116" style="stroke: #543edc; stroke-width: 1.5; stroke-dasharray: 3 3" />
    <rect x="495" y="26" width="150" height="38" rx="19" style="fill: #f3f1fd; stroke: #543edc; stroke-width: 2" />
    <text x="570" y="51" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #543edc">a fresh review</text>
   </g>
  </g>
  <g v-click="5">
    <rect x="508" y="124" width="6" height="52" rx="2" style="fill: #080635" />
    <Glyph kind="lock" :x="511" :y="106" />
    <text x="486" y="206" style="font-size: 16px; font-weight: 700; fill: #080635">checked before the team sees it</text>
  </g>
</Loops>
</div>

<!--
Back to the map from the first part.

[click] The exercise was the inner loop: design, write, test, with an agent in it.

[click] Before checkpoint 1 you put your decisions on the agent's desk.

[click] Before checkpoint 2 you made sure the check wasn't written by the author.

[click] Before checkpoint 3 you got a fresh review and decided what to do with it. Put the three together and you have the sentence of the day: the decisions on the desk are what you decided on purpose, and a check it didn't write and a fresh review are what checks itself.

[click] And look where that hands over: your fresh review and your gates run before the team's review and CI, not instead of them. What reaches the team is already checked. The rest of the outer loop is where agents are starting to show up too, as we saw earlier, and the same questions apply there. So take one of your own changes through those questions.
-->
