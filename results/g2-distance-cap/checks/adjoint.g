# GAP 4, with the GAP Character Table Library installed.
# This enumerates all necessary character candidates; it does not assert that
# each candidate embeds. The per-row assertion uses direct symmetric powers.
if LoadPackage("ctbllib") <> true then Error("CTblLib required"); fi;
SetPrintFormattingStatus("*stdout*",false);

DegreeInvariants := function(t, ad, n)
    local powers, cls, result, k, j, h;
    powers := List([1..n], i -> PowerMap(t,i));
    result := List([0..n], i -> 0);
    for cls in [1..NrConjugacyClasses(t)] do
        h := [1];
        for k in [1..n] do
            Add(h, Sum([1..k],j -> ad[powers[j][cls]]*h[k-j+1])/k);
        od;
        result := result + SizesConjugacyClasses(t)[cls]*h;
    od;
    return result/Size(t);
end;

CheckTable := function(name)
    local t, irr, triv, sq, candidate, chi, ad, mults, vec, gapcheck;
    t := CharacterTable(name);
    if t = fail then Error("Unknown character table: ",name); fi;
    irr := Irr(t);
    triv := TrivialCharacter(t);
    sq := PowerMap(t,2);
    Print("TABLE ",Identifier(t)," order=",Size(t),"\n");
    for candidate in [1..Length(irr)] do
        chi := irr[candidate];
        if chi[1] <> 7 or Number(chi,x->x=7) <> 1
           or chi <> ComplexConjugate(chi)
           or DeterminantOfCharacter(chi) <> triv then
            continue;
        fi;
        ad := ClassFunction(t,List([1..Length(chi)],
               j -> (chi[j]^2-chi[sq[j]])/2-chi[j]));
        mults := List(irr,x->ScalarProduct(t,ad,x));
        if not ForAll(mults,x->IsInt(x) and x >= 0) then
            Print("  7#",candidate," rejected, virtual adjoint\n");
            continue;
        fi;
        vec := DegreeInvariants(t,ad,4);
        gapcheck := List([1..4],
                 n->ScalarProduct(t,SymmetricParts(t,[ad],n)[1],triv));
        if vec{[2..5]} <> gapcheck then Error("SymmetricParts mismatch"); fi;
        Print("  7#",candidate," adjoint=",List(PositionsProperty(mults,
                    x->x>0),i->[i,mults[i]])," h[0..4]=",vec,"\n");
    od;
end;
Print("GAP ",GAPInfo.Version," CTblLib ",PackageInfo("ctbllib")[1].Version,"\n");
for name in ["L2(7)","2^3.L3(2)","L2(7).2","L2(8)","L2(13)","U3(3)","U3(3).2"] do
    CheckTable(name);
od;
QUIT;
