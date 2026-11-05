---
layout: default
outline: 5
tag: Why
---

# Writing code shrinks, <span class="dm-accent">design and review grow</span>

<!--
Zoom out to the whole lifecycle: the five phases you know. The muted bars are roughly where a team's time goes today. Most of it is implementation.

[click] The purple bars are where we think it goes once agents do the typing. Implementation drops from 40 to 15 percent. Design doubles, to 40. Testing stays big. Writing code got cheap. Knowing what to write, and checking it, did not.
-->

<p class="lead">Where a team's time goes per phase of the lifecycle, today and once agents do most of the typing. Our estimate from the Agentic SDLC assessment we run with teams.</p>
<div>
<svg class="dg" viewBox="0 0 860 320" style="margin-top: 0.6rem">
<defs><marker id="a4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker><marker id="p4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker></defs>
<path d="M50 225.0 H860" stroke="#f2f2f4" stroke-width="1"/><text x="44" y="229.0" text-anchor="end" class="dg-note">10%</text><path d="M50 170.0 H860" stroke="#f2f2f4" stroke-width="1"/><text x="44" y="174.0" text-anchor="end" class="dg-note">20%</text><path d="M50 115.0 H860" stroke="#f2f2f4" stroke-width="1"/><text x="44" y="119.0" text-anchor="end" class="dg-note">30%</text><path d="M50 60.0 H860" stroke="#f2f2f4" stroke-width="1"/><text x="44" y="64.0" text-anchor="end" class="dg-note">40%</text>
<path d="M50 280 H860" stroke="#4a4868" stroke-width="1"/>
<text x="114" y="304" text-anchor="middle" style="font-size:14px;font-weight:700">Planning</text><text x="274" y="304" text-anchor="middle" style="font-size:14px;font-weight:700">Analysis & design</text><text x="434" y="304" text-anchor="middle" style="font-size:14px;font-weight:700">Implementation</text><text x="594" y="304" text-anchor="middle" style="font-size:14px;font-weight:700">Testing & deploy</text><text x="754" y="304" text-anchor="middle" style="font-size:14px;font-weight:700">Maintenance</text>
<path d="M60 280 V229.0 Q60 225.0 64 225.0 H108 Q112 225.0 112 229.0 V280 Z" fill="#7b74b8"/><text x="86.0" y="217.0" text-anchor="middle" style="font-size:15px;font-weight:700">10%</text><path d="M220 280 V174.0 Q220 170.0 224 170.0 H268 Q272 170.0 272 174.0 V280 Z" fill="#7b74b8"/><text x="246.0" y="162.0" text-anchor="middle" style="font-size:15px;font-weight:700">20%</text><path d="M380 280 V64.0 Q380 60.0 384 60.0 H428 Q432 60.0 432 64.0 V280 Z" fill="#7b74b8"/><text x="406.0" y="52.0" text-anchor="middle" style="font-size:15px;font-weight:700">40%</text><path d="M540 280 V174.0 Q540 170.0 544 170.0 H588 Q592 170.0 592 174.0 V280 Z" fill="#7b74b8"/><text x="566.0" y="162.0" text-anchor="middle" style="font-size:15px;font-weight:700">20%</text><path d="M700 280 V229.0 Q700 225.0 704 225.0 H748 Q752 225.0 752 229.0 V280 Z" fill="#7b74b8"/><text x="726.0" y="217.0" text-anchor="middle" style="font-size:15px;font-weight:700">10%</text>
<rect x="560" y="0" width="14" height="14" rx="3" fill="#7b74b8"/><text x="580" y="12" style="font-size:13px">Today</text><g v-click><rect x="650" y="0" width="14" height="14" rx="3" fill="#543edc"/><text x="670" y="12" style="font-size:13px">Agent-native</text>
<path d="M116 280 V201.5 Q116 197.5 120 197.5 H164 Q168 197.5 168 201.5 V280 Z" fill="#543edc"/><text x="142.0" y="189.5" text-anchor="middle" style="font-size:15px;font-weight:700">15%</text><path d="M276 280 V64.0 Q276 60.0 280 60.0 H324 Q328 60.0 328 64.0 V280 Z" fill="#543edc"/><text x="302.0" y="52.0" text-anchor="middle" style="font-size:15px;font-weight:700">40%</text><path d="M436 280 V201.5 Q436 197.5 440 197.5 H484 Q488 197.5 488 201.5 V280 Z" fill="#543edc"/><text x="462.0" y="189.5" text-anchor="middle" style="font-size:15px;font-weight:700">15%</text><path d="M596 280 V174.0 Q596 170.0 600 170.0 H644 Q648 170.0 648 174.0 V280 Z" fill="#543edc"/><text x="622.0" y="162.0" text-anchor="middle" style="font-size:15px;font-weight:700">20%</text><path d="M756 280 V229.0 Q756 225.0 760 225.0 H804 Q808 225.0 808 229.0 V280 Z" fill="#543edc"/><text x="782.0" y="217.0" text-anchor="middle" style="font-size:15px;font-weight:700">10%</text></g>
</svg>
</div>

