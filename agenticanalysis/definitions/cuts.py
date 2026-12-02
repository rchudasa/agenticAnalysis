"""Every available cut, by name.

obj_cut_defs[object][name]  lambda objs, obj: <one True/False per object>
    Object cuts slim a collection; they never reject an event. ``obj`` is the
    collection being cut, after the cuts listed before this one. ``objs`` holds the
    other objects as they are at that point, for cuts that compare collections:
    primary objects defined above this one in objects.py after their cuts, those
    below it before theirs. Derived objects do not exist yet when primary objects
    are cut; the cuts of a derived object see the derived objects built before it.

evt_cut_defs[name]          lambda objs: <one True/False per event>
    Event cuts reject whole events. They are applied after the object cuts, one
    after another, and each becomes a row of the cutflow.

Defining a cut here does nothing by itself: a selection in configs/selections.yaml
has to list its name.

The thresholds below were written by the scaffold so that there is something to
run. They are starting values, not this analysis's cuts: replace them.
"""

import awkward as ak


# small factories, so that each entry below reads as what it does
def pt_above(threshold):
    return lambda objs, obj: obj.pt > threshold


def abs_eta_below(threshold):
    return lambda objs, obj: abs(obj.eta) < threshold


def at_least(name, n):
    return lambda objs: ak.num(objs[name], axis=1) >= n


def ditau_mass(objs):
    """Invariant mass of the two leading taus (needs ">=2 taus" before it)."""
    return objs["taus"][:, :2].sum().mass


def any_hlt(*paths):
    """OR of the HLT paths (without "HLT_") that the file has; fails if it has none."""
    def cut(objs):
        hlt = objs["hlt"]
        present = [path for path in paths if path in hlt.fields]
        if not present:
            raise KeyError(f"none of the HLT paths {paths} is in this file")
        fired = hlt[present[0]]
        for path in present[1:]:
            fired = fired | hlt[path]
        return fired
    return cut


obj_cut_defs = {
    "muons": {
        "pT > 5 GeV": pt_above(5),
        "pT > 10 GeV": pt_above(10),
        "pT > 20 GeV": pt_above(20),
        "pT > 30 GeV": pt_above(30),
        "|eta| < 2.4": abs_eta_below(2.4),
        "looseId": lambda objs, obj: obj.looseId,
        "mediumId": lambda objs, obj: obj.mediumId,
        "tightId": lambda objs, obj: obj.tightId,
    },
    "electrons": {
        "pT > 10 GeV": pt_above(10),
        "pT > 20 GeV": pt_above(20),
        "pT > 30 GeV": pt_above(30),
        "|eta| < 2.4": abs_eta_below(2.4),
        "|eta| < 2.5": abs_eta_below(2.5),
        "cutBased >= 2": lambda objs, obj: obj.cutBased >= 2,
        "cutBased >= 4": lambda objs, obj: obj.cutBased >= 4,
    },
    "photons": {
        "pT > 20 GeV": pt_above(20),
        "pT > 30 GeV": pt_above(30),
        "|eta| < 2.5": abs_eta_below(2.5),
        "cutBased >= 1": lambda objs, obj: obj.cutBased >= 1,
        "electronVeto": lambda objs, obj: obj.electronVeto,
    },
    "jets": {
        "pT > 20 GeV": pt_above(20),
        "pT > 30 GeV": pt_above(30),
        "pT > 50 GeV": pt_above(50),
        "|eta| < 2.4": abs_eta_below(2.4),
        "|eta| < 4.7": abs_eta_below(4.7),
    },
    "gens": {
        "pT > 5 GeV": pt_above(5),
        "pT > 10 GeV": pt_above(10),
        "pT > 20 GeV": pt_above(20),
        "|eta| < 2.4": abs_eta_below(2.4),
        "status 1": lambda objs, obj: obj.status == 1,
        "isLastCopy": lambda objs, obj: obj.hasFlags("isLastCopy"),
        "isPrompt": lambda objs, obj: obj.hasFlags("isPrompt"),
        "|pdgId| == 11": lambda objs, obj: abs(obj.pdgId) == 11,
        "|pdgId| == 13": lambda objs, obj: abs(obj.pdgId) == 13,
    },
    "taus": {
        "pT > 20 GeV": pt_above(20),
        "pT > 30 GeV": pt_above(30),
        "|eta| < 2.3": abs_eta_below(2.3),
        "|eta| < 2.4": abs_eta_below(2.4),
    },
}

evt_cut_defs = {
    "PV filter": lambda objs: objs["pvs"].npvsGood >= 1,
    ">=1 muons": at_least("muons", 1),
    ">=2 muons": at_least("muons", 2),
    ">=1 electrons": at_least("electrons", 1),
    ">=2 electrons": at_least("electrons", 2),
    ">=1 photons": at_least("photons", 1),
    ">=2 photons": at_least("photons", 2),
    ">=1 jets": at_least("jets", 1),
    ">=2 jets": at_least("jets", 2),
    "MET filters": lambda objs: objs["flags"].METFilters,
    ">=1 taus": at_least("taus", 1),
    ">=2 taus": at_least("taus", 2),
    "50 < m(tautau) < 100 GeV": lambda objs: (ditau_mass(objs) > 50) & (ditau_mass(objs) < 100),
    "m(tautau) outside 50-100 GeV": lambda objs: (ditau_mass(objs) <= 50) | (ditau_mass(objs) >= 100),
    # double-tau triggers, ORed; a path a file does not carry counts as not fired
    # (HPS30_..._OneProng_M5to80 is absent from part of the 2024 data)
    "pass triggers": any_hlt(
        "DoubleMediumDeepTauPFTauHPS35_L2NN_eta2p1",
        "DoubleMediumDeepTauPFTauHPS30_L2NN_eta2p1_OneProng_M5to80",
        "DoubleMediumDeepTauPFTauHPS30_L2NN_eta2p1_PFJet60",
        "DoubleMediumDeepTauPFTauHPS30_L2NN_eta2p1_PFJet75",
    ),
}
