# GAP 4 + CTblLib. Writes only the Lean constants, to standard output.
# Class indexing in the generated constants is zero-based.
if LoadPackage("ctbllib") <> true then Error("need CTblLib"); fi;
SetPrintFormattingStatus("*stdout*", false);
zeta := E(9);;
u := zeta + zeta^-1;;
fieldBasis := Basis(Field(Rationals,[u]),[1,u,u^2]);;
if Coefficients(fieldBasis,u^3) <> [-1,3,0] then Error("cubic relation"); fi;

ExportGroup := function(id, variable)
  local t, irr, chi, seen, s, ad, coeff, p2, p3, columns, i, mults;
  t := CharacterTable(id);
  irr := Irr(t);
  p2 := PowerMap(t,2);
  p3 := PowerMap(t,3);
  Print("def ",variable," : PowerData :=\n  ⟨",SizesConjugacyClasses(t),
    ",\n   ",p2-1,",\n   ",p3-1,"⟩\n\n");
  seen := [];
  for i in [1..Length(irr)] do
    chi := irr[i];
    if chi[1] <> 7 or Number(chi,x->x=7) <> 1
       or chi <> ComplexConjugate(chi)
       or DeterminantOfCharacter(chi) <> TrivialCharacter(t) then continue; fi;
    ad := ClassFunction(t,List([1..Length(chi)],
          k->(chi[k]^2-chi[p2[k]])/2-chi[k]));
    mults := List(irr,x->ScalarProduct(t,ad,x));
    if ForAny(mults,x->not IsInt(x) or x<0) or ad in seen then continue; fi;
    Add(seen,ad);
    columns := [];
    for s in ad do
      coeff := Coefficients(fieldBasis,s);
      if coeff = fail or not ForAll(coeff, IsInt) then Error("coefficient"); fi;
      if coeff[2] = 0 and coeff[3] = 0 then
        Add(columns, String(coeff[1]));
      else
        Add(columns,Concatenation("⟨",JoinStringsWithSeparator(List(coeff,String),", "), "⟩"));
      fi;
    od;
    Print("def ",variable,"Ad",i," : List Cubic :=\n  [",
          JoinStringsWithSeparator(columns,", "),"]\n\n");
  od;
end;
for p in [["L2(7)","l27"],["2^3.L3(2)","affine"],["L2(7).2","pgl27"],
          ["L2(8)","l28"],["L2(13)","l213"],["U3(3)","u33"],["U3(3).2","g22"]] do
    ExportGroup(p[1],p[2]);
od;
QUIT;
