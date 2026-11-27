"""Proposition 4 (SAS): Side-Angle-Side Triangle Congruence.

Render:
    .venv/bin/manim -ql examples/mathematics/sas_proposition4.py Proposition4SAS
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


class SlowScene(Scene):
    TIME_SCALE = 1.2

    def play(self, *args, **kwargs):
        kwargs["run_time"] = kwargs.get("run_time", 1.0) * self.TIME_SCALE
        return super().play(*args, **kwargs)

    def wait(self, duration: float = 1.0, *args, **kwargs):
        return super().wait(duration * self.TIME_SCALE, *args, **kwargs)


class Proposition4SAS(SlowScene):
    def construct(self):
        # Title
        title = Text("Proposition 4 (SAS)", font_size=40, weight=BOLD, color=WHITE)
        subtitle = Text("Two sides and the included angle determine a triangle", font_size=24, color=GREY_B)
        header = VGroup(title, subtitle).arrange(DOWN, buff=0.15).to_edge(UP, buff=0.4)
        self.play(Write(title), FadeIn(subtitle, shift=UP * 0.1), run_time=1.0)

        # Triangle DEF (fixed on the right)
        E = np.array([1.2, -1.6, 0.0])
        F = np.array([4.6, -1.6, 0.0])
        D = np.array([2.3, 1.0, 0.0])

        tri_def = Polygon(D, E, F, color=GOLD, stroke_width=4, fill_color=GOLD, fill_opacity=0.12)
        lbl_D = MathTex("D", color=GOLD).next_to(D, UP, buff=0.15)
        lbl_E = MathTex("E", color=GOLD).next_to(E, DOWN + LEFT, buff=0.12)
        lbl_F = MathTex("F", color=GOLD).next_to(F, DOWN + RIGHT, buff=0.12)

        tick_EF = tick_mark(E, F, count=1, color=GOLD)
        tick_ED = tick_mark(E, D, count=2, color=GOLD)
        ang_E = Angle(Line(E, F), Line(E, D), radius=0.45, color=GOLD)

        def_group = VGroup(tri_def, lbl_D, lbl_E, lbl_F, tick_EF, tick_ED, ang_E)

        # Triangle ABC (starts on the left, congruent to DEF)
        shift_vec = np.array([-5.4, 0.0, 0.0])
        A = D + shift_vec
        B = E + shift_vec
        C = F + shift_vec

        tri_abc = Polygon(A, B, C, color=BLUE_C, stroke_width=4, fill_color=BLUE_C, fill_opacity=0.15)
        lbl_A = MathTex("A", color=BLUE_C).next_to(A, UP, buff=0.15)
        lbl_B = MathTex("B", color=BLUE_C).next_to(B, DOWN + LEFT, buff=0.12)
        lbl_C = MathTex("C", color=BLUE_C).next_to(C, DOWN + RIGHT, buff=0.12)

        tick_BC = tick_mark(B, C, count=1, color=BLUE_C)
        tick_BA = tick_mark(B, A, count=2, color=BLUE_C)
        ang_B = Angle(Line(B, C), Line(B, A), radius=0.45, color=BLUE_C)

        abc_group = VGroup(tri_abc, lbl_A, lbl_B, lbl_C, tick_BC, tick_BA, ang_B)

        self.play(
            Create(tri_abc), FadeIn(lbl_A, lbl_B, lbl_C),
            Create(tri_def), FadeIn(lbl_D, lbl_E, lbl_F),
            run_time=1.2,
        )

        # Highlight equalities one by one: BA = ED, then BC = EF, then ∠ABC = ∠DEF
        eq_ba_ed = MathTex("BA = ED", font_size=30, color=YELLOW).to_edge(DOWN, buff=1.0)
        seg_ba = Line(B, A, color=YELLOW, stroke_width=6)
        seg_ed = Line(E, D, color=YELLOW, stroke_width=6)
        self.play(
            Create(tick_BA), Create(tick_ED),
            Create(seg_ba), Create(seg_ed),
            Write(eq_ba_ed),
            run_time=0.9,
        )
        self.wait(0.5)
        self.play(FadeOut(seg_ba), FadeOut(seg_ed), run_time=0.3)

        eq_bc_ef = MathTex("BC = EF", font_size=30, color=YELLOW).to_edge(DOWN, buff=1.0)
        seg_bc = Line(B, C, color=YELLOW, stroke_width=6)
        seg_ef = Line(E, F, color=YELLOW, stroke_width=6)
        self.play(
            Create(tick_BC), Create(tick_EF),
            Create(seg_bc), Create(seg_ef),
            ReplacementTransform(eq_ba_ed, eq_bc_ef),
            run_time=0.9,
        )
        self.wait(0.5)
        self.play(FadeOut(seg_bc), FadeOut(seg_ef), run_time=0.3)

        eq_ang = MathTex(r"\angle ABC = \angle DEF", font_size=30, color=YELLOW).to_edge(DOWN, buff=1.0)
        self.play(
            Create(ang_B), Create(ang_E),
            ReplacementTransform(eq_bc_ef, eq_ang),
            run_time=0.8,
        )
        self.play(Indicate(VGroup(ang_B, ang_E), color=YELLOW), run_time=0.7)

        # Given statement
        given = MathTex(
            r"BC = EF,\quad \angle ABC = \angle DEF,\quad BA = ED",
            font_size=30,
            color=WHITE,
        ).to_edge(DOWN, buff=1.0)
        self.play(ReplacementTransform(eq_ang, given), run_time=0.7)
        self.wait(0.6)

        # Step 1: Place B on E and BC along EF -> C lands on F
        step1 = Text("1. Place B on E and BC along EF: since BC = EF, C lands on F.", font_size=24, color=GREY_A)
        step1.to_edge(DOWN, buff=1.0)
        self.play(ReplacementTransform(given, step1), run_time=0.6)
        self.play(abc_group.animate.shift(-shift_vec), run_time=1.6, rate_func=smooth)
        self.play(Indicate(VGroup(lbl_C, lbl_F), color=GREEN_C), run_time=0.7)

        # Step 2: Angle ABC = Angle DEF -> BA falls along ED
        step2 = Text("2. Since ∠ABC = ∠DEF, side BA falls along ED.", font_size=24, color=GREY_A)
        step2.to_edge(DOWN, buff=1.0)
        self.play(ReplacementTransform(step1, step2), run_time=0.6)
        self.play(Indicate(VGroup(ang_B, ang_E), color=YELLOW), run_time=0.9)

        # Step 3: BA = ED -> A lands on D
        step3 = Text("3. Since BA = ED, vertex A lands on D.", font_size=24, color=GREY_A)
        step3.to_edge(DOWN, buff=1.0)
        self.play(ReplacementTransform(step2, step3), run_time=0.6)
        self.play(Indicate(VGroup(lbl_A, lbl_D), color=GREEN_C), run_time=0.8)

        # Step 4: Conclusion
        conclusion = MathTex(
            r"\therefore AC = DF \implies \triangle ABC \cong \triangle DEF \quad \blacksquare",
            font_size=32,
            color=GREEN_C,
        ).to_edge(DOWN, buff=1.0)
        self.play(
            ReplacementTransform(step3, conclusion),
            tri_abc.animate.set_stroke(GREEN_C, width=5),
            tri_def.animate.set_stroke(GREEN_C, width=5),
            run_time=1.0,
        )
        self.wait(1.5)


class Proposition26ASA(SlowScene):
    def construct(self):
        # Title
        title = Text("Proposition 26, Part 1 (ASA)", font_size=38, weight=BOLD, color=WHITE)
        subtitle = Text("Two angles and the included side determine a triangle", font_size=24, color=GREY_B)
        VGroup(title, subtitle).arrange(DOWN, buff=0.15).to_edge(UP, buff=0.4)
        self.play(Write(title), FadeIn(subtitle, shift=UP * 0.1), run_time=1.0)

        # Triangle DEF (on the right)
        E = np.array([1.2, -1.6, 0.0])
        F = np.array([4.6, -1.6, 0.0])
        D = np.array([2.3, 0.9, 0.0])

        tri_def = Polygon(D, E, F, color=GOLD, stroke_width=4, fill_color=GOLD, fill_opacity=0.12)
        lbl_D = MathTex("D", color=GOLD).next_to(D, UP, buff=0.15)
        lbl_E = MathTex("E", color=GOLD).next_to(E, DOWN + LEFT, buff=0.12)
        lbl_F = MathTex("F", color=GOLD).next_to(F, DOWN + RIGHT, buff=0.12)

        tick_EF = tick_mark(E, F, count=1, color=GOLD)
        ang_E = Angle(Line(E, F), Line(E, D), radius=0.45, color=GOLD)
        ang_F = Angle(Line(F, D), Line(F, E), radius=0.45, color=GOLD)

        # Triangle ABC (on the left, initially with AB > DE for proof by contradiction)
        shift_vec = np.array([-5.5, 0.0, 0.0])
        B = E + shift_vec
        C = F + shift_vec
        H = D + shift_vec
        # Extend BA past H so AB > DE
        A = B + 1.38 * (H - B)

        tri_abc = Polygon(A, B, C, color=BLUE_C, stroke_width=4, fill_color=BLUE_C, fill_opacity=0.15)
        lbl_A = MathTex("A", color=BLUE_C).next_to(A, UP, buff=0.15)
        lbl_B = MathTex("B", color=BLUE_C).next_to(B, DOWN + LEFT, buff=0.12)
        lbl_C = MathTex("C", color=BLUE_C).next_to(C, DOWN + RIGHT, buff=0.12)

        tick_BC = tick_mark(B, C, count=1, color=BLUE_C)
        ang_B = Angle(Line(B, C), Line(B, A), radius=0.45, color=BLUE_C)
        ang_C = Angle(Line(C, A), Line(C, B), radius=0.45, color=BLUE_C)

        self.play(
            Create(tri_abc), FadeIn(lbl_A, lbl_B, lbl_C),
            Create(tri_def), FadeIn(lbl_D, lbl_E, lbl_F),
            run_time=1.2,
        )

        # Highlight equalities one by one: BC = EF, ∠ABC = ∠DEF, ∠BCA = ∠EFD
        eq_bc_ef = MathTex("BC = EF", font_size=30, color=YELLOW).to_edge(DOWN, buff=1.0)
        seg_bc = Line(B, C, color=YELLOW, stroke_width=6)
        seg_ef = Line(E, F, color=YELLOW, stroke_width=6)
        self.play(
            Create(tick_BC), Create(tick_EF),
            Create(seg_bc), Create(seg_ef),
            Write(eq_bc_ef),
            run_time=0.9,
        )
        self.wait(0.5)
        self.play(FadeOut(seg_bc), FadeOut(seg_ef), run_time=0.3)

        eq_ang_b = MathTex(r"\angle ABC = \angle DEF", font_size=30, color=YELLOW).to_edge(DOWN, buff=1.0)
        self.play(
            Create(ang_B), Create(ang_E),
            ReplacementTransform(eq_bc_ef, eq_ang_b),
            run_time=0.8,
        )
        self.play(Indicate(VGroup(ang_B, ang_E), color=YELLOW), run_time=0.6)

        eq_ang_c = MathTex(r"\angle BCA = \angle EFD", font_size=30, color=YELLOW).to_edge(DOWN, buff=1.0)
        self.play(
            Create(ang_C), Create(ang_F),
            ReplacementTransform(eq_ang_b, eq_ang_c),
            run_time=0.8,
        )
        self.play(Indicate(VGroup(ang_C, ang_F), color=YELLOW), run_time=0.6)

        # Step 1: Suppose AB != DE, assume AB > DE, cut off BH = DE and draw dashed CH
        step1 = Text("Suppose AB > DE. Cut off BH = DE on AB and draw CH.", font_size=24, color=GREY_A)
        step1.to_edge(DOWN, buff=1.0)
        dot_H = Dot(H, color=RED_C)
        lbl_H = MathTex("H", color=RED_C).next_to(H, LEFT, buff=0.14)
        seg_BH = Line(B, H, color=YELLOW, stroke_width=6)
        seg_ED = Line(E, D, color=YELLOW, stroke_width=6)
        tick_BH = tick_mark(B, H, count=2, color=YELLOW)
        tick_ED = tick_mark(E, D, count=2, color=YELLOW)
        self.play(
            ReplacementTransform(eq_ang_c, step1),
            FadeIn(dot_H, lbl_H),
            Create(seg_BH), Create(seg_ED),
            Create(tick_BH), Create(tick_ED),
            run_time=1.0,
        )
        self.wait(0.5)
        self.play(FadeOut(seg_BH), FadeOut(seg_ED), run_time=0.3)

        seg_CH = DashedLine(C, H, color=RED_C, stroke_width=3.5)
        tri_hbc = Polygon(H, B, C, color=RED_C, stroke_width=4, fill_color=RED_C, fill_opacity=0.18)
        self.play(Create(seg_CH), FadeIn(tri_hbc), run_time=0.8)

        # Step 2: By SAS, △HBC ≅ △DEF -> ∠HCB = ∠EFD = ∠BCA
        step2 = MathTex(
            r"\triangle HBC \cong \triangle DEF \text{ (SAS)} \implies \angle HCB = \angle EFD = \angle BCA",
            font_size=26,
            color=RED_C,
        ).to_edge(DOWN, buff=1.0)
        ang_HCB = Angle(Line(C, H), Line(C, B), radius=0.65, color=RED_C)
        self.play(
            ReplacementTransform(step1, step2),
            Indicate(tri_hbc, color=YELLOW),
            Indicate(tri_def, color=YELLOW),
            run_time=1.0,
        )
        self.play(Create(ang_HCB), run_time=0.6)
        self.play(Indicate(VGroup(ang_HCB, ang_C), color=RED_C), run_time=0.8)

        # Step 3: Contradiction -> keep △HBC visible and emphasize ∠HCB is strictly part of ∠BCA
        step3 = Text("Impossible! ∠HCB is strictly part of ∠BCA, so ∠HCB ≠ ∠BCA.", font_size=24, color=YELLOW)
        step3.to_edge(DOWN, buff=1.0)
        self.play(ReplacementTransform(step2, step3), run_time=0.7)
        self.play(
            Indicate(ang_HCB, color=RED_C),
            Indicate(ang_C, color=BLUE_C),
            run_time=0.9,
        )
        self.wait(0.5)

        # Step 4: Contradiction came from assuming AB > ED -> so AB = ED
        step4 = Text("This contradiction came from assuming AB > ED, so AB = ED.", font_size=24, color=GREEN_C)
        step4.to_edge(DOWN, buff=1.0)
        tri_abc_fixed = Polygon(H, B, C, color=GREEN_C, stroke_width=5, fill_color=GREEN_C, fill_opacity=0.15)
        self.play(
            ReplacementTransform(step3, step4),
            FadeOut(ang_HCB, seg_CH, dot_H, lbl_H, tri_hbc, tick_BH, tick_ED),
            Transform(tri_abc, tri_abc_fixed),
            lbl_A.animate.next_to(H, UP, buff=0.15),
            ang_C.animate.become(Angle(Line(C, H), Line(C, B), radius=0.45, color=BLUE_C)),
            run_time=1.1,
        )
        self.wait(0.5)

        conclusion = MathTex(
            r"\therefore \triangle ABC \cong \triangle DEF \text{ (by SAS)} \quad \blacksquare",
            font_size=32,
            color=GREEN_C,
        ).to_edge(DOWN, buff=1.0)
        self.play(
            ReplacementTransform(step4, conclusion),
            tri_def.animate.set_stroke(GREEN_C, width=5),
            run_time=1.0,
        )
        self.wait(1.5)
