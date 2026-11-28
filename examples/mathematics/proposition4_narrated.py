"""Narrated animation for Congruence and Euclid's Elements, Book I, Proposition 4 (SAS).

Render:
    .venv/bin/manim -ql examples/mathematics/proposition4_narrated.py Proposition4Narrated
"""

from manim import *
import numpy as np


def tick_mark(p1: np.ndarray, p2: np.ndarray, count: int = 1, length: float = 0.18, color=WHITE) -> VGroup:
    """Create tick marks perpendicular to segment p1-p2 at its midpoint."""
    mid = (p1 + p2) / 2
    d = p2 - p1
    u = d / np.linalg.norm(d)
    perp = np.array([-u[1], u[0], 0.0])
    marks = VGroup()
    offsets = [0.0] if count == 1 else [-0.07, 0.07]
    for off in offsets:
        c = mid + off * u
        marks.add(Line(c - (length / 2) * perp, c + (length / 2) * perp, color=color, stroke_width=3))
    return marks


class Proposition4Narrated(Scene):
    def construct(self):
        # Attach the generated voiceover (~39.5s)
        self.add_sound("media/audio/proposition4_sas.mp3")

        # 0s - 11s: Congruence introduction & superposition demo
        title = Text("Congruence & Proposition 4 (SAS)", font_size=36, weight=BOLD, color=WHITE)
        subtitle = Text("Euclid's Elements, Book I", font_size=22, color=GREY_B)
        VGroup(title, subtitle).arrange(DOWN, buff=0.12).to_edge(UP, buff=0.35)
        self.play(Write(title), FadeIn(subtitle, shift=UP * 0.1), run_time=1.5)

        E = np.array([1.2, -1.3, 0.0])
        F = np.array([4.5, -1.3, 0.0])
        D = np.array([2.2, 1.1, 0.0])
        tri_def = Polygon(D, E, F, color=GOLD, stroke_width=4, fill_color=GOLD, fill_opacity=0.12)
        lbl_D = MathTex("D", color=GOLD).next_to(D, UP, buff=0.14)
        lbl_E = MathTex("E", color=GOLD).next_to(E, DOWN + LEFT, buff=0.12)
        lbl_F = MathTex("F", color=GOLD).next_to(F, DOWN + RIGHT, buff=0.12)

        shift_vec = np.array([-5.4, 0.0, 0.0])
        A, B, C = D + shift_vec, E + shift_vec, F + shift_vec
        tri_abc = Polygon(A, B, C, color=BLUE_C, stroke_width=4, fill_color=BLUE_C, fill_opacity=0.15)
        lbl_A = MathTex("A", color=BLUE_C).next_to(A, UP, buff=0.14)
        lbl_B = MathTex("B", color=BLUE_C).next_to(B, DOWN + LEFT, buff=0.12)
        lbl_C = MathTex("C", color=BLUE_C).next_to(C, DOWN + RIGHT, buff=0.12)
        abc_group = VGroup(tri_abc, lbl_A, lbl_B, lbl_C)

        cap1 = Text("Congruent figures coincide exactly when placed on top of one another.", font_size=22, color=GREY_A)
        cap1.to_edge(DOWN, buff=1.0)
        self.play(
            Create(tri_abc), FadeIn(lbl_A, lbl_B, lbl_C),
            Create(tri_def), FadeIn(lbl_D, lbl_E, lbl_F),
            Write(cap1),
            run_time=2.0,
        )
        self.wait(1.5)
        # Slide onto DEF and back
        self.play(abc_group.animate.shift(-shift_vec), run_time=2.0, rate_func=smooth)
        self.wait(1.0)
        self.play(abc_group.animate.shift(shift_vec), run_time=1.8, rate_func=smooth)
        self.wait(1.2)

        # 11s - 28s: Proposition 4 (SAS) — two sides and included angle -> third side & remaining angles
        cap2 = Text("Proposition 4: Two sides equal, and the included angle equal...", font_size=22, color=YELLOW)
        cap2.to_edge(DOWN, buff=1.0)
        self.play(ReplacementTransform(cap1, cap2), run_time=1.0)

        tick_BA = tick_mark(B, A, count=2, color=YELLOW)
        tick_ED = tick_mark(E, D, count=2, color=YELLOW)
        seg_ba = Line(B, A, color=YELLOW, stroke_width=6)
        seg_ed = Line(E, D, color=YELLOW, stroke_width=6)
        self.play(Create(tick_BA), Create(tick_ED), Create(seg_ba), Create(seg_ed), run_time=1.5)
        self.wait(0.8)
        self.play(FadeOut(seg_ba, seg_ed), run_time=0.5)

        tick_BC = tick_mark(B, C, count=1, color=YELLOW)
        tick_EF = tick_mark(E, F, count=1, color=YELLOW)
        seg_bc = Line(B, C, color=YELLOW, stroke_width=6)
        seg_ef = Line(E, F, color=YELLOW, stroke_width=6)
        self.play(Create(tick_BC), Create(tick_EF), Create(seg_bc), Create(seg_ef), run_time=1.5)
        self.wait(0.8)
        self.play(FadeOut(seg_bc, seg_ef), run_time=0.5)

        ang_B = Angle(Line(B, C), Line(B, A), radius=0.45, color=YELLOW)
        ang_E = Angle(Line(E, F), Line(E, D), radius=0.45, color=YELLOW)
        self.play(Create(ang_B), Create(ang_E), run_time=1.4)
        self.play(Indicate(VGroup(ang_B, ang_E), color=YELLOW), run_time=1.2)
        self.wait(1.0)

        cap3 = Text("...then the third sides and remaining angles are equal too.", font_size=22, color=GREEN_C)
        cap3.to_edge(DOWN, buff=1.0)
        seg_ac = Line(A, C, color=GREEN_C, stroke_width=6)
        seg_df = Line(D, F, color=GREEN_C, stroke_width=6)
        self.play(ReplacementTransform(cap2, cap3), Create(seg_ac), Create(seg_df), run_time=1.5)
        self.play(
            tri_abc.animate.set_stroke(GREEN_C, width=5),
            tri_def.animate.set_stroke(GREEN_C, width=5),
            FadeOut(seg_ac, seg_df),
            run_time=1.5,
        )
        self.wait(3.8)

        # 28s - 40s: S-A-S Rule summary
        sas_badge = MathTex(
            r"\text{S-A-S Rule: } \triangle ABC \cong \triangle DEF \quad \blacksquare",
            font_size=34,
            color=GREEN_C,
        ).to_edge(DOWN, buff=1.0)
        self.play(ReplacementTransform(cap3, sas_badge), run_time=1.5)
        self.wait(10.0)
