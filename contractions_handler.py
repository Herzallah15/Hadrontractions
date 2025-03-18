from itertools import combinations
class qrk:
# a class to generate quarks that remember from  which  hadron  they   are
    def __init__(self, hadron, ff, flvr, qrk_hdrn_p):
        self.hadron     = hadron
        self.ff         = ff
# corresponds to the numerical factor, with which the hadron is multiplied
        self.hadron     = hadron
        self.hdrn_t     = self.hadron.ghdrn_t()
# corresponds  to   the  hadron   type,   in   which   the   quark   lives
        self.mntm       = self.hadron.gmntm()
# corresponds       to      the      momentum      of      the      hadron
        self.flvr       = flvr
# corresponds       to      the        flavor        of     the      quark
        self.qrk_hdrn_p = qrk_hdrn_p
# corresponds    to    the    quark    position    inside    the    hadron

# The following four get-functions  are  to  obtain  the  above  properties
    def ghadron():
        return self.hadron
    def gff(self):
        return self.ff
    def ghdrn_t(self):
        return self.hdrn_t
    def gmntm(self):
        return self.mntm
    def gflvr(self):
        return self.flvr
    def gqrk_hdrn_p(self):
        return self.qrk_hdrn_p


################################################################################################
################################################################################################
################################################################################################
################################################################################################
################################################################################################
################################################################################################
################################################################################################
################################################################################################
################################################################################################
################################################################################################



class hdrn:
# a class to generate one single-hadron state, that  has no  superposition
# this will be the most important calss, from which all other classes with
# multihadrons      and      superpositions      will     be     generated
# as shown below all properties of the hadron are inherited by the  quarks
    def __init__(self, ff, hdrn_t, mntm, *qrks, barness = False):
        self.ff      = ff
# ff corresponds to the numerical factor multiplied by the qurak structure
        self.hdrn_t  = hdrn_t
# hdrn_t corresponds to the type of the hadron. It must end with B in case
# the     hadron     is         taken     to         be     in         bar
        self.mntm    = mntm
# mntm    is     the      momentum       carried       by    the    hadron
        if len(qrks) > 0 and isinstance(qrks[-1], bool):
            self.qrks = qrks[:-1]
            self.barness = qrks[-1]
        else:
            self.qrks = qrks
            self.barness = barness
# qrks corresponds to the flavor structure of the  hadron,  they  must  be
# given  in   the   correct   order,   e.g.,    for   Nucleonp   we   have
# flavor structure is uud, and hence, qrks must be given as: 'u', 'u', 'd'
# barness   will     be     used   as  True in   the  bar  fuction,  which
# creates          the          corresponding    bar-version of the hadron
# The following  get-functions are   to obtain    the    above  properties
    def gff(self):
        return self.ff
    def ghdrn_t(self):
        return self.hdrn_t
    def gmntm(self):
        return self.mntm
    def gqrks(self):
        return list(self.qrks)
    def gbarness(self):
        return self.barness
    def gallprp(self):
        return [self.hdrn_t, self.mntm, list(self.qrks), self.barness]
    def gAhdrn(self):
        return [self]
# The following  get-functions are   to obtain    the    above  properties
    def O(self, ffex = None):
# function to generate a list of all    quarks     inside     the   hadron
# it     can    take     an argument "ffex" if we need the quark structure
# multiplied     by an  extra  factor, as required for multi-hadron states
# like h2 and h3s. When  the  hdrn-type     object     is    called    via 
# bar,     the     block     under  "if barness"         is      evaluated
# otherwise, the block under "if not barness" will be executed accordingly
        operator     = []
        nmrclfctr    = [1 for i in self.gqrks()]
        if ffex == None:
            nmrclfctr[0] = self.gff()
        else:
            nmrclfctr[0] = self.gff() * ffex
        if not self.barness:
            for i, qr in enumerate(self.qrks):
                operator.append(qrk(self, nmrclfctr[i], qr, i))
            return operator
        elif self.barness:
            karm = len(self.qrks) - 1
            for i, qr in enumerate(self.qrks):
                operator.append(qrk(self, nmrclfctr[i], qr, karm - i))
            return operator
        else:
            raise TypeError(f"Error in generating the list containing the flavor structure of the hadron")
    def __eq__(self, other):
        return isinstance(other, hdrn) and self.gallprp() == other.gallprp()
    def __add__(self, other):
        if isinstance(other, hdrn):
# add 2 single hadrons to each  others    to    form    a    superposition
            if self == other:
                nff = self.gff() + other.gff()
                return hdrn(nff, self.hdrn_t, self.mntm, *self.qrks, barness = self.barness)
            else:
                return mhdrn(2, self, other)
        elif isinstance(other, mhdrn):
# add  one   single   hadron   to  a   superposition   of  single  hadrons
            nwmhdrn    = []
            appearence = 0
            for i, hadron in enumerate(other.gAhdrn()):
# see if  the self can be added to one of the hadrons of the superposition
                if (hadron == self) and (appearence == 0):
                    nhdrn = hadron + self
                    nwmhdrn.append(nhdrn)
                    appearence += 1
                else:
                    nwmhdrn.append(hadron)
            if appearence == 0:
# if self was not already added, then add it    to     the   superposition
                nwlngt  = other.glngt()  + 1
                nwmhdrn.append(self)
                return mhdrn(nwlngt, *nwmhdrn)
            else:
# if self is already added,  then just   return  the  total  superposition
                nwlngt  = other.glngt()
                return mhdrn(nwlngt, *nwmhdrn)
    def __radd__(self, other):
        if isinstance(other, mhdrn):
            return self + other
        else:
            raise TypeError(f"Unsupported operand type(s) for +")
    def __sub__(self, other):
        if isinstance(other, hdrn):
            return self + (-1 * other)
        elif isinstance(other, mhdrn):
            return self + (-1 * other)
    def __rsub__(self, other):
        if isinstance(other, hdrn):
            return other + (-1 * self)
        elif isinstance(other, mhdrn):
            return other + (-1 * self)
        else:
            raise TypeError(f"Unsupported operand type(s) for -")

    def __mul__(self, other):
        if isinstance(other, (int, float)):#Include sp.Basic, sp.Number
# multiply     a       single       hadron       with       a       number
            nff = other * (self.gff())
            return hdrn(nff, self.hdrn_t, self.mntm, *self.qrks, barness=self.barness)
        elif isinstance(other, hdrn):
# multiply two single hadrons with each others to build  a  rank-2  tensor
            return h2(self, other)
        elif isinstance(other, mhdrn):
# multiply one single hadron with a superposition of     single    hadrons
            nh2 = []
            for hadron in other.gAhdrn():
                nh2.append(self * hadron)
            return mh2(other.glngt(), *nh2)
        elif isinstance(other, h2):
# multiply one single hadron  with   rank-2  tensor  (i.e. a h2-object) to
# build  a     rank-3     tensor    i.e.,    a   three-hadron state object
# of          the         type              h3           ( three Hadrons )
            hdrnpair = h2(self, other.ghdrn1())
            return h3(hdrnpair, other.ghdrn2())
        elif isinstance(other, mh2):
            nh3 = []
            for two_hadrons in other.gAhdrn():
                nh3.append(self * two_hadrons)
            return mh3(other.glngt(), *nh3)
    def __rmul__(self, other):
        if isinstance(other, (int, float)): #Include sp.Basic, sp.Number
            return self * other
        elif isinstance(other, mhdrn):
            nh2 = []
            for hadron in other.gAhdrn():
                nh2.append(hadron * self)
            return mh2(other.glngt(), *nh2)
        elif isinstance(other, h2):
            return h3(other, self)
        elif isinstance(other, mh2):
            nh3 = []
            for two_hadrons in other.gAhdrn():
                nh3.append(two_hadrons * self)
            return mh3(other.glngt(), *nh3)
        raise TypeError(f"Unsupported operand type(s) for *")

    def __truediv__(self, other):
# multiply one single hadron  with   rank-2  tensor  (i.e. a h2-object) to
# divide     a       single        hadron        with       a       number
        if isinstance(other, (int, float)): #Include sp.Basic, sp.Number
            nff = (self.gff())/other
            return hdrn(nff, self.hdrn_t, self.mntm, *self.qrks, barness=self.barness)
    def __rtruediv__(self, other):
        if isinstance(other, (int, float)): #Include sp.Basic, sp.Number
            return self / other
        else:
            raise TypeError(f"Unsupported operand type(s) for /")

################################################################################################
################################################################################################
################################################################################################
################################################################################################
################################################################################################
################################################################################################
################################################################################################
################################################################################################
################################################################################################
################################################################################################


def barOH(hdrn_state):
# function     to     generate    the   bar version of a one single-hadron
    ff     = hdrn_state.gff()
    mntm   = hdrn_state.gmntm()
    qrks   = hdrn_state.gqrks()
# if the hadron is to be taken in bar, then its name will    be    changed
# B is removed  when  taking  the  bar of a hadron which is already in bar
# or  B is   added    in  when     the    hadron    is    not    in    bar
    if hdrn_state.ghdrn_t()[-1] == 'B':
        print("You are taking the bar of a hadron already in bar!\n")
        print("Notice that quark positions in a bar-bar hadron follow the order")
        print("of the flavor structure in the bar hadron.")
        hdrn_t = hdrn_state.ghdrn_t()[:-1]
    else:
        hdrn_t = hdrn_state.ghdrn_t() + 'B'
    nwqrks = []
    for i in qrks:
        if i[-1] == 'B':
            nwqrks.append(i[0])
        else:
            nwqrks.append(i + 'B')
    nwqrks.reverse()
    return hdrn(ff, hdrn_t, mntm, *nwqrks, barness = True)
def bar(hdrn_state):
# this is the main function that is going to be used to generate  the  bar
# for arbitrary state of hadrons, i.e.  single  hadron,  multihadrons  and
# also                                                      superpositions
    if isinstance(hdrn_state, hdrn):
# generate the bar      version         for         a        single-hadron
        return barOH(hdrn_state)
    elif isinstance(hdrn_state, mhdrn):
# generate the bar      version     for  a superposition of single-hadrons
        nwhdrns = []
        for hadron in hdrn_state.gAhdrn():
            nwhdrns.append(barOH(hadron))
        return  mhdrn(hdrn_state.glngt(), *nwhdrns)
    elif isinstance(hdrn_state, h2):
# generate the bar      version for  a    h2-type operator (rank-2 tensor)
        hdrn1 = barOH(hdrn_state.ghdrn1())
        hdrn2 = barOH(hdrn_state.ghdrn2())
        return h2(hdrn2, hdrn1)
    elif isinstance(hdrn_state, mh2):
# generate   the     bar     version for    a      multi-h2-hadron   state
        nwh2 = []
        for tnsr in hdrn_state.gAhdrn():
            hdrn1 = barOH(tnsr.ghdrn1())
            hdrn2 = barOH(tnsr.ghdrn2())
            nwh2.append(h2(hdrn2, hdrn1))
        return mh2(hdrn_state.glngt(), *nwh2)
    elif isinstance(hdrn_state, h3):
# generate the bar      version for  a    h3-type operator (rank-3 tensor)
        hdrn1 = barOH(hdrn_state.ghdrn1())
        hdrn2 = barOH(hdrn_state.ghdrn2())
        hdrn3 = barOH(hdrn_state.ghdrn3())
        nhdrnpair = hdrn3 * hdrn2
        return h3(nhdrnpair, hdrn1)
    elif isinstance(hdrn_state, mh3):
# generate   the     bar     version for    a      multi-h3-hadron   state
        nwh3 = []
        for tnsr in hdrn_state.gAhdrn():
            hdrn1 = barOH(tnsr.ghdrn1())
            hdrn2 = barOH(tnsr.ghdrn2())
            hdrn3 = barOH(tnsr.ghdrn3())
            nhdrnpair = hdrn3 * hdrn2
            nwh3.append(h3(nhdrnpair, hdrn1))
        return mh3(hdrn_state.glngt(), *nwh3)


################################################################################################
################################################################################################
################################################################################################
################################################################################################
################################################################################################
################################################################################################
################################################################################################
################################################################################################
################################################################################################
################################################################################################

class mhdrn:
# this  calss  is  a  superposition     of     single-hadron     operators
    def __init__(self, sts_n, *hdrns):
        self.sts_n = sts_n
# sts_n = number of states. It tells how many hadorns are in superposition
        self.hdrns = hdrns
# hdrns              are                    hdrn-type              objects

# get-functions to extract all   relevant     infromations  from the mhdrn
    def glngt(self):
# function      to      get      the    length    of   the   superposition
        return self.sts_n
    def gOhdrn(self, nhdrn):
# function         to           pick       up        hadron number "nhdrn"
        return self.hdrns[nhdrn]
    def gAhdrn(self):
# function         to           give    all   hadrons in the superposition
        return list(self.hdrns)
    def __add__(self, other):
# add        two       mhdrn       states       to       each       others
        if isinstance(other, mhdrn):
            added_sts_n = other.glngt()  + self.glngt()
            added_hdrns = other.gAhdrn() + self.gAhdrn()
            return mhdrn(added_sts_n, *added_hdrns)
        elif isinstance(other, hdrn):
# add  one   single   hadron   to  a   superposition   of  single  hadrons
            nwmhdrn    = []
            appearence = 0
            for i, hadron in enumerate(self.gAhdrn()):
# see if  the self can be added to one of the hadrons of the superposition
                if (hadron == other) and (appearence == 0):
                    nhdrn = hadron + other
                    nwmhdrn.append(nhdrn)
                    appearence += 1
                else:
                    nwmhdrn.append(hadron)
            if appearence == 0:
# if self was not already added, then add it    to     the   superposition
                nwlngt  = self.glngt()  + 1
                nwmhdrn.append(other)
                return mhdrn(nwlngt, *nwmhdrn)
            else:
# if self is already added,  then just   return  the  total  superposition
                nwlngt  = self.glngt()
                return mhdrn(nwlngt, *nwmhdrn)
    def __radd__(self, other):
        if isinstance(other, hdrn):
            return self + other
        else:
            raise TypeError(f"Unsupported operand type(s) for +")
    def __sub__(self, other):
        if isinstance(other, mhdrn):
            return self + (-1 * other)
        elif isinstance(other, hdrn):
            return self + (-1 * other)

    def __rsub__(self, other):
        if isinstance(other, mhdrn):
            return other + (-1 * self)
        elif isinstance(other, hdrn):
            return other + (-1 * self)
        else:
            raise TypeError(f"Unsupported operand type(s) for -")
# multiply   an   mhdrn-object       state       with       a       number
    def __mul__(self, other):#Inlcude now multiplication with mhdrn and h2!
        if isinstance(other, (int, float)):#Include sp.Basic, sp.Number
            nwhdrns = []
            for hadron in self.gAhdrn():
                nwhdrns.append(other * hadron)
            return mhdrn(self.sts_n, *nwhdrns)
        elif isinstance(other, hdrn):
# multiply one single hadron with a superposition of     single    hadrons
            nh2 = []
            for hadron in self.gAhdrn():
                nh2.append(hadron * other)
            return mh2(self.glngt(), *nh2)
        elif isinstance(other, mh2):
            h3container = []
            totalngth   = self.glngt() * other.glngt()
            for hadron in self.gAhdrn():
                for tnsr in other.gAhdrn():
                    h3container.append(hadron * tnsr)
            return mh3(totalngth, *h3container)
    def __rmul__(self, other): #Include sp.Basic, sp.Number
        if isinstance(other, (int, float)):
            return self * other
        elif isinstance(other, hdrn):
            nh2 = []
            for hadron in self.gAhdrn():
                nh2.append(other * hadron)
            return mh2(self.glngt(), *nh2)
        elif isinstance(other, mh2):
            h3container = []
            totalngth   = self.glngt() * other.glngt()
            for hadron in self.gAhdrn():
                for tnsr in other.gAhdrn():
                    h3container.append(tnsr * hadron)
            return mh3(totalngth, *h3container)
        else:
            raise TypeError(f"wrong multiplication with multihadron state")
# divide    an    mhdrn-object       state       with       a       number
    def __truediv__(self, other): #Include sp.Basic, sp.Number
        if isinstance(other, (int, float)):
            nwhdrns = []
            for hadron in self.gAhdrn():
                nwhdrns.append(hadron/other)
            return mhdrn(self.sts_n, *nwhdrns)

    def __rtruediv__(self, other): #Include sp.Basic, sp.Number
        if isinstance(other, (int, float)):
            nwhdrns = []
            for hadron in self.gAhdrn():
                nwhdrns.append(hadron/other)
            return mhdrn(self.sts_n, *nwhdrns)
        else:
            raise TypeError(f"wrong division with multihadron state")

########################


class h2:
# a class  to  generate     a     two-hadron     state     (rank-2 tensor)
    def __init__(self, hdrn1, hdrn2):
# hdrn1 is the first  hadron  while      hdrn2 is the      second      one
        self.hdrn1   = hdrn1
        self.hdrn2   = hdrn2
        self.ff1     = (self.hdrn1).gff()
        self.ff2     = (self.hdrn2).gff()
# ff1  and   ff2   are   the   numerical   factors  inside hdrn1 and hdrn2
# functions to  get the   individual   hadrons   of   the   tensor product
    def gsprnf(self):
        return self.ff1 * self.ff2
    def ghdrn1(self):
        return hdrn(self.ff1 * self.ff2, (self.hdrn1).ghdrn_t(), (self.hdrn1).gmntm(), *(self.hdrn1).gqrks(), barness = (self.hdrn1).gbarness())
    def ghdrn2(self):
        return hdrn(1, (self.hdrn2).ghdrn_t(), (self.hdrn2).gmntm(), *(self.hdrn2).gqrks(), barness = (self.hdrn2).gbarness())
    def gAhdrn(self):
        return [self.ghdrn1(), self.ghdrn2()]
    def __eq__(self, other):
        return isinstance(other, h2) and (self.ghdrn1() == other.ghdrn1()) and (self.ghdrn2() == other.ghdrn2())
    def __add__(self, other):
        if isinstance(other, h2):
            if self == other:
                nhdrn1 = self.ghdrn1() + other.ghdrn1()
                return h2(nhdrn1, self.ghdrn2())
            else:
                return mh2(2, self, other)
        elif isinstance(other, mh2):
# add one zwhdrn-type object to a  superposition  of  zwhdrn-type  objects
            nwh2    = []
            appearence = 0
            for i, towhadrons in enumerate(other.gAhdrn()):
# see if  the self can be added to one of the hadrons of the superposition
                if (towhadrons == self) and (appearence == 0):
                    nthdrns = towhadrons + self
                    nwh2.append(nthdrns)
                    appearence += 1
                else:
                    nwh2.append(towhadrons)
            if appearence == 0:
# if self was not already added, then add it    to     the   superposition
                nwlngt  = other.glngt()  + 1
                nwh2.append(self)
                return mh2(nwlngt, *nwh2)
            else:
# if self is already added,  then just   return  the  total  superposition
                nwlngt  = other.glngt()
                return mh2(nwlngt, *nwh2)
    def __radd__(self, other):
        if isinstance(other, mh2):
            return self + other
        else:
            raise TypeError(f"Unsupported operand type(s) for +")
    def __sub__(self, other):
        if isinstance(other, h2):
            return self + (-1 * other)
        elif isinstance(other, mh2):
            return self + (-1 * other)
    def __rsub__(self, other):
        if isinstance(other, h2):
            return other + (-1 * self)
        elif isinstance(other, mh2):
            return other + (-1 * self)
        else:
            raise TypeError(f"Unsupported operand type(s) for -")
    def __mul__(self, other):
        if isinstance(other, (int, float)): #Include sp.Basic, sp.Number
# multiply     a       single       h2-type       with      a    number
            nhdrn1 = other * self.ghdrn1()
            return h2(nhdrn1, self.ghdrn2())
        elif isinstance(other, hdrn):
# multiply one single hadron with  rank-2 tensor (i.e.m a h2-object) to 
# build  a     rank-3     tensor    i.e.,    a   three-hadron state object
# of          the         type             h3          ( drei Hadrons )
            return h3(self, other)
    def __rmul__(self, other):
        if isinstance(other, (int, float)): #Include sp.Basic, sp.Number
            return self * other
        elif isinstance(other, hdrn):
            hdrnpair = h2(other, self.ghdrn1())
            return h3(hdrnpair, self.ghdrn2())
        raise TypeError(f"Unsupported operand type(s) for *")

    def __truediv__(self, other):
# divide     a       single        hadron        with       a       number
        if isinstance(other, (int, float)): #Include sp.Basic, sp.Number
# multiply     a       single       h2-type       with      a    number
            nhdrn1 = self.ghdrn1() / other
            return h2(nhdrn1, self.ghdrn2())
    def __rtruediv__(self, other):
        if isinstance(other, (int, float)): #Include sp.Basic, sp.Number
            return self / other
        else:
            raise TypeError(f"Unsupported operand type(s) for /")


########################

class mh2:
# this  class  is  a  superposition      of      two-hadrons     operators
    def __init__(self, sts_n, *h2s):
        self.sts_n = sts_n
# sts_n = states number.  It tells how many 2-hadorns are in superposition
        self.h2s = h2s
# h2s              are                  h2-type              objects

# get-functions to extract all   relevant     infromations  from the mhdrn
    def glngt(self):
# function      to      get      the      length      of     the     state
        return self.sts_n
    def gOhdrn(self, nhdrn):
# function         to            pick   up  one  term of the superposition
        return self.h2s[nhdrn]
    def gAhdrn(self):
# function         to           give    all   states  in the superposition
        return list(self.h2s)
    def __add__(self, other):
# add        two      mh2       states       to       each       others
        if isinstance(other, mh2):
            added_sts_n = other.glngt()  + self.glngt()
            added_hdrns = other.gAhdrn() + self.gAhdrn()
            return mh2(added_sts_n, *added_hdrns)
        elif isinstance(other, h2):
# add  one   single   tnsor   to  a   superposition    of  single   tnsors
            nwh2    = []
            appearence = 0
            for i, tnsor in enumerate(self.gAhdrn()):
# see if  the self can be added to one of the tnsors of the superposition
                if (tnsor == other) and (appearence == 0):
                    nhdrn = tnsor + other
                    nwh2.append(nhdrn)
                    appearence += 1
                else:
                    nwh2.append(tnsor)
            if appearence == 0:
# if self was not already added, then add it    to     the   superposition
                nwlngt  = self.glngt()  + 1
                nwh2.append(other)
                return mh2(nwlngt, *nwh2)
            else:
# if self is already added,  then just   return  the  total  superposition
                nwlngt  = self.glngt()
                return mh2(nwlngt, *nwh2)
    def __radd__(self, other):
        if isinstance(other, h2):
            return self + other
        else:
            raise TypeError(f"Unsupported operand type(s) for +")
    def __sub__(self, other):
        if isinstance(other, mh2):
            return self + (-1 * other)
        elif isinstance(other, h2):
            return self + (-1 * other)
    def __rsub__(self, other):
        if isinstance(other, mh2):
            return other + (-1 * self)
        elif isinstance(other, h2):
            return other + (-1 * self)
        else:
            raise TypeError(f"Unsupported operand type(s) for -")

# multiply   a   mh2-object       state       with       a       number
    def __mul__(self, other): #Include sp.Basic, sp.Number
        if isinstance(other, (int, float)):
            nwh2s = []
            for tnsor in self.gAhdrn():
                nhdrn1 = tnsor.ghdrn1() * other
                nwh2s.append(h2(nhdrn1, tnsor.ghdrn2()))
            return mh2(self.sts_n, *nwh2s)
        elif isinstance(other, hdrn):
            nh3 = []
            for two_hadrons in self.gAhdrn():
                nh3.append(two_hadrons * other)
            return mh3(self.glngt(), *nh3)
        elif isinstance(other, mh1):
            h3container = []
            totalngth   = self.glngt() * other.glngt()
            for hadron in other.gAhdrn():
                for tnsr in self.gAhdrn():
                    h3container.append(tnsr * hadron)
            return mh3(totalngth, *h3container)
    def __rmul__(self, other): #Include sp.Basic, sp.Number
        if isinstance(other, (int, float)):
            return self * other
        elif isinstance(other, hdrn):
            nh3 = []
            for two_hadrons in self.gAhdrn():
                nh3.append(other * two_hadrons)
            return mh3(self.glngt(), *nh3)
        elif isinstance(other, mh1):
            h3container = []
            totalngth   = self.glngt() * other.glngt()
            for hadron in other.gAhdrn():
                for tnsr in self.gAhdrn():
                    h3container.append(hadron * tnsr)
            return mh3(totalngth, *h3container)
        else:
            raise TypeError(f"wrong multiplication with multihadron state")
# divide    an    mhdrn-object       state       with       a       number
    def __truediv__(self, other): #Include sp.Basic, sp.Number
        if isinstance(other, (int, float)):
            nwh2s = []
            for tnsor in self.gAhdrn():
                nhdrn1 = tnsor.ghdrn1() / other
                nwh2s.append(h2(nhdrn1, tnsor.ghdrn2()))
            return mh2(self.sts_n, *nwh2s)
    def __rtruediv__(self, other): #Include sp.Basic, sp.Number
        if isinstance(other, (int, float)):
            return self / other
        else:
            raise TypeError(f"wrong division with multihadron state")



########################
########################

class h3:
# a class  to  generate     a    three-hadron     state     (rank-3 tensor)
    def __init__(self, hdrn_pair, hdrn3):
        self.hdrn_pair  = hdrn_pair
        self.hdrn1      = (self.hdrn_pair).ghdrn1()
        self.hdrn2      = (self.hdrn_pair).ghdrn2()
        self.hdrn3      = hdrn3
# hdrn1, hdrn2, hdrn3 are the first, second and third hadron, repsectively
        self.ff1        = (self.hdrn1).gff()
        self.ff2        = (self.hdrn2).gff()
        self.ff3        = (self.hdrn3).gff()
        self.totalff    = self.ff1 * self.ff2 * self.ff3
# ff1, ff2 and ff2 are the numerical factors inside hdrn1, hdrn2 and hdrn3
# functions to  get the   individual   hadrons   of   the   tensor product
    def gsprnf(self):
        return self.totalff
    def ghdrn1(self):
        return hdrn(self.totalff, (self.hdrn3).ghdrn_t(), (self.hdrn3).gmntm(), *(self.hdrn3).gqrks(), barness = (self.hdrn3).gbarness())
    def ghdrn2(self):
        return hdrn(1, (self.hdrn2).ghdrn_t(), (self.hdrn2).gmntm(), *(self.hdrn2).gqrks(), barness = (self.hdrn2).gbarness())
    def ghdrn3(self):
        return hdrn(1, (self.hdrn3).ghdrn_t(), (self.hdrn3).gmntm(), *(self.hdrn3).gqrks(), barness = (self.hdrn3).gbarness())
    def gAhdrn(self):
        return [self.ghdrn1(), self.ghdrn2(), self.ghdrn3()]
    def __eq__(self, other):
        return isinstance(other, h3) and self.ghdrn1() == other.ghdrn1() and self.ghdrn2() == other.ghdrn2() and self.ghdrn3() == other.ghdrn3()
    def __add__(self, other):
        if isinstance(other, h3):
            if self == other:
                nhdrn1 = self.ghdrn1() + other.ghdrn1()
                nhdrn_pair = nhdrn1 * self.ghdrn2()
                return h3(nhdrn_pair, self.ghdrn3())
            else:
                return mh3(2, self, other)
        elif isinstance(other, mh3):
# add one zwhdrn-type object to a  superposition   of     h3-type  objects
            nwh3    = []
            appearence = 0
            for i, thrhadrons in enumerate(other.gAhdrn()):
# see if  the self can be added to one of the hadrons of the superposition
                if (thrhadrons == self) and (appearence == 0):
                    nthdrns = thrhadrons + self
                    nwh3.append(nthdrns)
                    appearence += 1
                else:
                    nwh3.append(thrhadrons)
            if appearence == 0:
# if self was not already added, then add it    to     the   superposition
                nwlngt  = other.glngt()  + 1
                nwh3.append(self)
                return mh3(nwlngt, *nwh3)
            else:
# if self is already added,  then just   return  the  total  superposition
                nwlngt  = other.glngt()
                return mh3(nwlngt, *nwh3)
    def __radd__(self, other):
        if isinstance(other, mh3):
            return self + other
        else:
            raise TypeError(f"Unsupported operand type(s) for +")
    def __sub__(self, other):
        if isinstance(other, h3):
            return self + (-1 * other)
        elif isinstance(other, mh3):
            return self + (-1 * other)

    def __rsub__(self, other):
        if isinstance(other, h3):
            return other + (-1 * self)
        elif isinstance(other, mh3):
            return other + (-1 * self)
        else:
            raise TypeError(f"Unsupported operand type(s) for -")
    def __mul__(self, other):
        if isinstance(other, (int, float)): #Include sp.Basic, sp.Number
# multiply     a       single       h3-type       with      a    number
            nhdrn1     = other * self.ghdrn1()
            nhdrn_pair = nhdrn1 * self.ghdrn2()
            return h3(nhdrn_pair, self.ghdrn3())
    def __rmul__(self, other):
        if isinstance(other, (int, float)): #Include sp.Basic, sp.Number
            return self * other
        else:
            raise TypeError(f"Unsupported operand type(s) for *")

    def __truediv__(self, other):
        if isinstance(other, (int, float)): #Include sp.Basic, sp.Number
# multiply     a       single       h3-type       with      a    number
            nhdrn1     =  self.ghdrn1() / other
            nhdrn_pair = nhdrn1 * self.ghdrn2()
            return h3(nhdrn_pair, self.ghdrn3())
    def __rtruediv__(self, other):
        if isinstance(other, (int, float)): #Include sp.Basic, sp.Number
            return self / other
        else:
            raise TypeError(f"Unsupported operand type(s) for /")






########################


class mh3:
# this  class  is  a  superposition      of    three-hadrons     operators
    def __init__(self, sts_n, *h3s):
        self.sts_n = sts_n
# sts_n = states number.  It tells how many 3-hadorns are in superposition
        self.h3s = h3s
# h3s               are                    h3-type                 objects
# get-functions to extract all   relevant     infromations  from the mhdrn
    def glngt(self):
# function      to      get      the      length      of     the     state
        return self.sts_n
    def gOhdrn(self, nhdrn):
# function         to            pick   up  one  term of the superposition
        return self.h3s[nhdrn]
    def gAhdrn(self):
# function         to           give    all   states  in the superposition
        return list(self.h3s)
    def __add__(self, other):
# add        two      mh2       states       to       each       others
        if isinstance(other, mh3):
            added_sts_n = other.glngt()  + self.glngt()
            added_hdrns = other.gAhdrn() + self.gAhdrn()
            return mh3(added_sts_n, *added_hdrns)
        elif isinstance(other, h3):
# add    one  h3-type object to a  superposition   of     h3-type  objects
            nwh3    = []
            appearence = 0
            for i, thrhadrons in enumerate(self.gAhdrn()):
# see if  the self can be added to one of the hadrons of the superposition
                if (thrhadrons == other) and (appearence == 0):
                    nthdrns = thrhadrons + other
                    nwh3.append(nthdrns)
                    appearence += 1
                else:
                    nwh3.append(thrhadrons)
            if appearence == 0:
# if self was not already added, then add it    to     the   superposition
                nwlngt  = self.glngt()  + 1
                nwh3.append(other)
                return mh3(nwlngt, *nwh3)
            else:
# if self is already added,  then just   return  the  total  superposition
                nwlngt  = self.glngt()
                return mh3(nwlngt, *nwh3)
    def __radd__(self, other):
        if isinstance(other, h3):
            return self + other
        else:
            raise TypeError(f"Unsupported operand type(s) for +")
    def __sub__(self, other):
        if isinstance(other, mh3):
            return self + (-1 * other)
        elif isinstance(other, h3):
            return self + (-1 * other)
    def __rsub__(self, other):
        if isinstance(other, mh3):
            return other + (-1 * self)
        elif isinstance(other, h3):
            return other + (-1 * self)
        else:
            raise TypeError(f"Unsupported operand type(s) for -")
# multiply   a   mh2-object       state       with       a       number
    def __mul__(self, other): #Include sp.Basic, sp.Number
        if isinstance(other, (int, float)):
            nwh3s = []
            for tnsor in self.gAhdrn():
                nhdrn1     = other * tnsor.ghdrn1()
                nhdrn_pair = nhdrn1 * tnsor.ghdrn2()
                nwh3s.append(h3(nhdrn_pair, tnsor.ghdrn3()))
            return mh3(self.sts_n, *nwh3s)
    def __rmul__(self, other): #Include sp.Basic, sp.Number
        if isinstance(other, (int, float)):
            return self * other
        else:
            raise TypeError(f"wrong multiplication with multihadron state")
# divide    an    mhdrn-object       state       with       a       number
    def __truediv__(self, other): #Include sp.Basic, sp.Number
        if isinstance(other, (int, float)):
            nwh3s = []
            for tnsor in self.gAhdrn():
                nhdrn1     = tnsor.ghdrn1() / other
                nhdrn_pair = nhdrn1 * tnsor.ghdrn2()
                nwh3s.append(h3(nhdrn_pair, tnsor.ghdrn3()))
            return mh3(self.sts_n, *nwh3s)
    def __rtruediv__(self, other): #Include sp.Basic, sp.Number
        if isinstance(other, (int, float)):
            return self / other
        else:
            raise TypeError(f"wrong division with multihadron state")





################################################################################################
################################################################################################
################################################################################################
###### Now    we  use the above classes to define some of the common  hadorn    operators ######
################################################################################################
################################################################################################
################################################################################################
################################################################################################
################################################################################################
################################################################################################
fls = False
def Delta(ispin, mntm1 = None):
    if mntm1 == None:
        mntm = 1
    else:
        mntm = mntm1
    state = {3/2: hdrn(1, 'Delta+3/2', mntm, 'u', 'u', 'u', barness = fls), 1/2:  hdrn(3**(1/2), 'Delta+1/2', mntm, 'u', 'u', 'd', barness = fls),
           -1/2:  hdrn(3**(1/2), 'Delta-1/2', mntm, 'u', 'd', 'd', barness = fls),-3/2: hdrn(1, 'Delta-3/2', mntm, 'd', 'd', 'd', barness = fls)}
    if ispin in state:
        return state[ispin]
    else:
        raise TypeError(f"Error: First argument of delta must be the isospin and it mus be in 3/2, 1/2, -1/2 or -3/2")
def Sigma(ispin, mntm1 = None):
    if mntm1 == None:
        mntm = 1
    else:
        mntm = mntm1
    state = {1: hdrn(1, 'Sigma+1', mntm, 'u', 'u', 's', barness = fls), 0:  hdrn(2**(1/2), 'Sigma 0', mntm, 'u', 'd', 's', barness = fls),
           -1:  hdrn(1, 'Sigma-1', mntm, 'd', 'd', 'd', barness = fls)}
    if ispin in state:
        return state[ispin]
    else:
        raise TypeError(f"Error: First argument of sigma must be the isospin and it mus be in 1, 0 or -1")
def Nucleon(ispin, mntm1 = None):
    if mntm1 == None:
        mntm = 1
    else:
        mntm = mntm1
    state = {1/2: hdrn(1, 'nucleon+1', mntm, 'u', 'u', 'd', barness = fls), -1/2:  hdrn(-1, 'nucleon-1', mntm, 'd', 'd', 'u', barness = fls)}
    if ispin in state:
        return state[ispin]
    else:
        raise TypeError(f"Error: First argument of nucleon must be the isospin and it mus be in 1/2 or -1/2")
def Xi(ispin, mntm1 = None):
    if mntm1 == None:
        mntm = 1
    else:
        mntm = mntm1
    state = {1: hdrn(1, 'xi+1/2', mntm, 's', 's', 'u', barness = fls), -1:  hdrn(-1, 'xi-1/2', mntm, 's', 's', 'd', barness = fls)}
    if ispin in state:
        return state[ispin]
    else:
        raise TypeError(f"Error: First argument of xi must be the isospin and it mus be in 1/2 or -1/2")
def Lambda(mntm1 = None):
    if mntm1 == None:
        mntm = 1
    else:
        mntm = mntm1
    return hdrn(1, 'lambda 0', mntm, 'u', 'd', 's', barness = fls)
def Omega(mntm1 = None):
    if mntm1 == None:
        mntm = 1
    else:
        mntm = mntm1
    return hdrn(1, 'omega 0', mntm, 's', 's', 's', barness = fls)
def Kaon(ispin, mntm1 = None):
    if mntm1 == None:
        mntm = 1
    else:
        mntm = mntm1
    state = {'+': hdrn(1, 'K+', mntm, 'u', 'sB', barness = fls), 0:  hdrn(1, 'K0', mntm, 'd', 'sB', barness = fls)
            , '-':  hdrn(-1, 'K-', mntm, 'uB', 's', barness = fls)}
    if ispin in state:
        return state[ispin]
    else:
        raise TypeError(f"Error: First argument of kaon must be the its type, i.e. +, - or 0 ")

def Pion(ispin, mntm1 = None):
    if mntm1 == None:
        mntm = 1
    else:
        mntm = mntm1
    state = {'+': hdrn(1, 'Pi+', mntm, 'dB', 'u', barness = fls), '-':  hdrn(-1, 'Pi-', mntm, 'uB', 'd', barness = fls)
            , 0:  hdrn(1/2**(1/2), 'Pi0', mntm, 'dB', 'd', barness = fls) + hdrn(-1/2**(1/2), 'Pi0', mntm, 'uB', 'u', barness = fls)}
    if ispin in state:
        return state[ispin]
    else:
        raise TypeError(f"Error: First argument of kaon must be the its type, i.e. +, - or 0 ")

#Pip = [1, [2.2, 1], "M"]
#Pim = [-1, [1.2, 2], "M"]
#Pi0 = [[1/(sp.sqrt(2)), [2.2, 2],'M'], [-1/(sp.sqrt(2)), [1.2, 1],'M']]

################################################################################################
################################################################################################
################################################################################################
######    now     we   define operators which  live in some specific   time     slices    ######
################################################################################################
################################################################################################
################################################################################################
################################################################################################
################################################################################################
################################################################################################
#0 ist source, 1 ist sink

#Go_Through_All_Again and perform Simplification for a diagram_container!
#Make add more consistent
#Generate plots


class dgrm_container:
    def __init__(self, *dgrms):
        self.dgrms = dgrms
    def gdgrms(self):
        sp1      = list(self.dgrms)
        print("length gdrms:", len(sp1))
        seen     = set()
        nwdgrms  = []
        for i1, diagram1 in enumerate(sp1):
            if i1 in seen:
                continue
            for i2, diagram2 in enumerate(sp1[i1+1:], start = i1+1):
                if i2 in seen:
                    continue
                if diagram1 == diagram2:
                    diagram1 = diagram1 + diagram2
                    seen.add(i2)
            nwdgrms.append(diagram1)
        return nwdgrms
    def __add__(self, other):
        if isinstance(other, int) and other == 0:
            return self
        elif isinstance(other, dgrm_container):
            ndgrms0 = self.gdgrms() + other.gdgrms()
            ndgrms1 = dgrm_container(*ndgrms0)
            ndgrms  = ndgrms1.gdgrms()
            return dgrm_container(*ndgrms)
        elif isinstance(other, dgrm):
            ndgrms  = []
            counter = 0
            for diagram in self.gdgrms():
                if diagram == other and counter == 0:
                    ndgrms.append(other + diagram)
                    counter += 1 
                else:
                    ndgrms.append(diagram)
            if counter == 0:
                ndgrms.append(other)
                return dgrm_container(*ndgrms)
            else:
                return dgrm_container(*ndgrms)
    def __radd__(self, other):
        if isinstance(other, int) and other == 0:
            return self + other
        elif isinstance(other, dgrm):
            return self + other
        else:
            raise TypeError("Undefined addition +operator")

class prpgtr:
# a class to store the contracted quark    pair    into    a    propagator
    def __init__(self, factor, quark1, quark2):
        self.quark1 = quark1
        self.quark2 = quark2
        self.factor = factor
    def gqrk1(self):
        return self.quark1
    def gqrk2(self):
        return self.quark2
    def gbar(self):
        if (self.quark1).gflvr()[-1] == 'B':
            return self.quark1
        else:
            return self.quark2
    def gnbar(self):
        if (self.quark1).gflvr()[-1] != 'B':
            return self.quark1
        else:
            return self.quark2
    def gff(self):
        return self.factor
    def numbering(self):
        return [self.gnbar().gnmbr(), self.gbar().gnmbr()]
    def __mul__(self, other):
        if isinstance(other, prpgtr):
            nff = self.gff() * other.gff()
            return dgrm(nff, *(self, other))
        elif isinstance(other, dgrm):
            nwprpgtrs = other.gpropagators() + [self]
            nff = self.gff()
            for propagator in nwprpgtrs:
                nff *= propagator.gff()
            return dgrm(nff, *nwprpgtrs)
    def __rmul__(self, other):
        if isinstance(other, dgrm):
            return self * other
        else:
            raise TypeError(f"Error: Undefined multiplication with a propagator")
    def gallprp(self):
        return [self.quark1.gallprp(), self.quark2.gallprp()]
    def __eq__(self, other):
        return isinstance(other, prpgtr) and (other.gqrk1() == self.gqrk1()) and (other.gqrk1() == self.gqrk1())

def sgn_dgrm(*prpgtrs):
    permuted_elements = []
    for propagator in prpgtrs:
        if not isinstance(propagator, prpgtr):
            raise TypeError("You are trying to calculate the grassmann sing for a non-propagator-typed object")
        order    = propagator.numbering()
        quark    = order[0]
        quarkbar = order[1]
        permuted_elements.append(quark)
        permuted_elements.append(quarkbar)
    inversions = 0
    nF = len(permuted_elements)
    for i in range(nF):
        for j in range(i + 1, nF):
            if permuted_elements[i] > permuted_elements[j]:
                inversions += 1
    sign = (-1) ** inversions
    return sign
def tl_ff_prp(*prpgtrs):
    nff = 1
    for propagator in prpgtrs:
        nff *= propagator.gff()
    return nff

def einzigartige_prpgtrs(*prpgtrs):
    for propagator in prpgtrs:
        if not isinstance(propagator, prpgtr):
            raise TypeError("Problem with comparing propagators")
    gesehene_quarks = []

    for prp in prpgtrs:
        q1, q2 = prp.gqrk1(), prp.gqrk2()
        if q1 in gesehene_quarks or q2 in gesehene_quarks:
            return False
        gesehene_quarks.append(q1)
        gesehene_quarks.append(q2)
    return True

def deep_tuple(lst):
    return tuple(deep_tuple(item) if isinstance(item, list) else item for item in lst)

class dgrm:
    def __init__(self, factor, *prpgtrs):
        self.prpgtrs = prpgtrs
        self.factor  = factor
    def gpropagators(self):
        return list(self.prpgtrs)
    def gff(self):
        return self.factor
    # mehr funktionen um Informationen rauszuholen
    def __mul__(self, other):
        if isinstance(other, dgrm):
            nwprpgtrs = self.gpropagators() + other.gpropagators()
            nff = 1
            for propagator in nwprpgtrs:
                nff *= propagator.gff()
            return dgrm(nff, *nwprpgtrs)
        elif isinstance(other, prpgtr):
            nwprpgtrs = self.gpropagators() + [other]
            nff = 1
            for propagator in nwprpgtrs:
                nff *= propagator.gff()
            return dgrm(nff, *nwprpgtrs)
    def __rmul__(self, other):
        if isinstance(other, prpgtr):
            return self * other
        else:
            raise TypeError(f"Error: Undefined multiplication with a diagram")
    def gff(self):
        return self.factor
    def show(self):
        list_of_propagators = []
        for propagator in self.gpropagators():
            q1 = propagator.gbar()
            q2 = propagator.gnbar()
            list_of_propagators.append([[q2.gtm(), q2.ghdrn_n(), q2.gqrk_hdrn_p()], [q1.gtm(), q1.ghdrn_n(), q1.gqrk_hdrn_p()]])
        return [self.gff(), list_of_propagators]
    def __add__(self, other):
        if isinstance(other, int) and other == 0:
            return self
        elif isinstance(other, dgrm):
            if self == other:
                nff = self.gff() + other.gff()
                if nff == 0:
                    return 0
                else:
                    return dgrm(nff, *self.gpropagators())
            else:
                return dgrm_container(self, other)
        elif isinstance(other, dgrm_container):
            ndgrms  = []
            counter = 0
            for diagram in other.gdgrms():
                if diagram == self and counter == 0:
                    ndgrms.append(self + diagram)
                    counter += 1 
                else:
                    ndgrms.append(diagram)
            if counter == 0:
                ndgrms.append(self)
                return dgrm_container(*ndgrms)
            else:
                return dgrm_container(*ndgrms)
            #else:
            #    raise TypeError("Error: Failed to add a diagram to a set of diagrams")
    def __radd__(self, other):
        if isinstance(other, int) and other == 0:
            return self
        elif isinstance(other, dgrm):
            return self + other
        elif isinstance(other, dgrm_container):
            return self + other
        else:
            raise TypeError("Undefined addition +operator with diagrams")
    def __eq__(self, other):
        if isinstance(other, dgrm) and len(self.gpropagators()) == len(other.gpropagators()):
            prps_in_self  = []
            prps_in_other = []
            for propagator in self.gpropagators():
                prps_in_self.append(propagator.gallprp())
            for propagator in other.gpropagators():
                prps_in_other.append(propagator.gallprp())
            return set(map(deep_tuple, prps_in_self)) == set(map(deep_tuple, prps_in_other))
        else:
            return False




def creatograms(quarkline):
# creatogram         takes           quark     line   of      the     form
# {flvr1:[qrks...], flvr2:[qrks...], ....} and creates out   of  it    all
# possible diagrams and gives them at the end in form of a  dgrm_container
# object. it proceeds                      as                      follows
# it uses contractor to 1. generate a list of all possible propagators for
# each                                                              flavor
    def contractor(list1, list2):
# one list of list1, list2 contains some specific quark type and the other
# list contains the the same quark type but in bar, both  lists  have  the
# same                                                              length
        if len(list1) != len(list2):
            raise ErrorType("unequal number of q and qbar")
        number_of_prp = len(list1)
        contracted_list = []
        for quark1 in list1:
            for quark2 in list2:
                nff = quark1.gff() * quark2.gff()
                contracted_list.append(prpgtr(nff, quark1, quark2))
# now in contracted_list we have all possible   propagators, this now must
# be filtered to propagators that appear in the same term and those  which
# do not    appear     in         the          same        term     (line)
# by that we mean: if we have (q1 * q2_B) * (q3 * q4_B), then so far   the
# output of contractor would be [P12, P14, P32], however in the    diagram
# we construct later, P12 and  P14 cannot appear in the    same   diagram!
# so to construct diagrams out of contracted_list, we see how many  quarks
# we have, then the the diagram has the length of the quarks/2, so we take
# all combinations of propagators, for which non of the propagators    are
# equal                  to                  each                   others
        return [dgrm(tl_ff_prp(*komb), *komb) for komb in combinations(contracted_list, number_of_prp) if einzigartige_prpgtrs(*komb)]
# the output of contractor is now a list, whose elements are superpositons
    sets_of_flvr = {}
    flavorlist   = []
# a map containing all sets of propagators according  to    the     flavor
    for flavor in quarkline:
        if flavor[-1] != 'B':
            flavorlist.append(flavor)
    for flavor in flavorlist:
        flavorB = flavor + 'B'
        sets_of_flvr[flavor] = contractor(quarkline[flavor], quarkline[flavorB])
# at the end sets_of_flvr[flavor] contains a map of propagators multiplied
# each line in this map contains set of propagators in superpositions,i.e.
# the final result of the diagram is obtained by multiplying all     lines
# of   different      flavors           with           each         others
    generate_diagrams  = 0
    if len(flavorlist) == 1:
# here we have only one flavor, i.e. the final result is obtained       by
# summing the diagrams in the list   contractor     to     each     others
        flvr1 = flavorlist[0]
        for diagram in sets_of_flvr[flvr1]:
# diagram is a dgrm_container-typed oject, i.e. it represents the  sum  of
# all diagrams and hence the final result before doing  the simplification
            generate_diagrams += diagram
        return generate_diagrams
    elif len(flavorlist) == 2:
        flvr1 = flavorlist[0]
        flvr2 = flavorlist[1]
        final_diagram_list = []
        for diagram1 in sets_of_flvr[flvr1]:
            for diagram2 in sets_of_flvr[flvr2]:
                final_diagram_list.append(diagram1 * diagram2)
        for i, diagram in enumerate(final_diagram_list):
            dgrmsing              = sgn_dgrm(*diagram.gpropagators())
            nff                   = dgrmsing * diagram.gff()
            final_diagram_list[i] = dgrm(nff, *diagram.gpropagators())
        for diagram in final_diagram_list:
            generate_diagrams += diagram
        return generate_diagrams
    elif len(flavorlist) == 3:
        flvr1 = flavorlist[0]
        flvr2 = flavorlist[1]
        flvr3 = flavorlist[2]
        final_diagram_list = []
        for diagram1 in sets_of_flvr[flvr1]:
            for diagram2 in sets_of_flvr[flvr2]:
                for diagram3 in sets_of_flvr[flvr3]:
                    final_diagram_list.append(diagram1 * diagram2 * diagram3)
        for i, diagram in enumerate(final_diagram_list):
            dgrmsing              = sgn_dgrm(diagram.gpropagators())
            nff                   = dgrmsing * diagram.gff()
            final_diagram_list[i] = dgrm(nff, *diagram.gpropagators())
        for diagram in final_diagram_list:
            generate_diagrams += diagram
        return generate_diagrams
    elif len(flavorlist) == 4:
        flvr1 = flavorlist[0]
        flvr2 = flavorlist[1]
        flvr3 = flavorlist[2]
        flvr4 = flavorlist[3]
        final_diagram_list = []
        for diagram1 in sets_of_flvr[flvr1]:
            for diagram2 in sets_of_flvr[flvr2]:
                for diagram3 in sets_of_flvr[flvr3]:
                    for diagram4 in sets_of_flvr[flvr4]:
                        final_diagram_list.append(diagram1 * diagram2 * diagram3 * diagram4)
        for i, diagram in enumerate(final_diagram_list):
            dgrmsing              = sgn_dgrm(diagram.gpropagators())#kommalhier
            nff                   = dgrmsing * diagram.gff()
            final_diagram_list[i] = dgrm(nff, *diagram.gpropagators())
        for diagram in final_diagram_list:
            generate_diagrams += diagram
        return generate_diagrams
    else:
        print("Ask Herz to update the wicktract-code")
        print("to involve more that 4 different flavors at the same time!")
        raise TypeError("Error!")



class OpTimeSlice:
# a class which takes states of hadronsors and associate each hadron  with
# the corresponding number and time. In case the     hadrons    are     in
# superposition, it generates a list of each hadrons in each term  of  the
# superposition. This is important step before performing the contractions
    def __init__(self, tm, hdrn_state):
        self.tm         = tm
# superposition, it generates a list of each hadrons in each term  of  the
# tm corresponds to the time, 0 for source, 1 for        sink and anything
# for                         the                                current/s
        self.hdrn_state = hdrn_state
# hdrn_state  is   an  object  of  the  type hdrn/mhdrn/h2/mh2/h3  or  mh3

# hdrn_state  is   an  object  of  the  type hdrn/mhdrn/h2/mh2/h3  or  mh3
    def organizeH(self):
        stntme = {}
# stntme means a  hadronic  state on   a given   time, i.e.  state_on_time
# stntme will be of the form {0: [hdrn, hdrn,..], 1:[hdrn, hdrn, ..], ...}
# the numbers correspond to  the  numbering  in  the  superposition,  e.g.
# if we    have      n*pi   +  xi*pi,  stntme  = {0: [n, pi], 1: [xi, pi]}
        if isinstance(self.hdrn_state, (hdrn, h2, h3)):
            statstic_hadrons0 = (self.hdrn_state).gAhdrn()
# a list containing either one hadron, or two hadrons,  or  three  hadrons
# here      we      do      not      have     a   superposition of hadrons
            nwhdrns = []
# newhadrons=nwhdrns is a list of hadrons existing within time  and number
            counter = 0
# counter is needed to   give    the     number     of     the     hadrons
            if self.tm == 0:
# if the hadron is on source, i.e. tm = 0, then we numbering is   reversed
                statstic_hadrons = reversed(statstic_hadrons0)
            else:
                statstic_hadrons = statstic_hadrons0
            for hadron in statstic_hadrons:
                nwhdrns.append(hdrn_ontime(self.tm, counter, hadron))
                counter += 1
            stntme[0] = nwhdrns
        elif isinstance(self.hdrn_state, (mhdrn, mh2, mh3)):
            superposition = (self.hdrn_state).gAhdrn()
# A list containing all   hdrn/h2 or h3   objects   of the   superposition
            sprpstncntr = 0
# at the end, sprpstncntr denotes the numbe r of  superpositions  we  have 
            for st in superposition:
                statstic_hadrons0 = st.gAhdrn()
# st.gAhdrn() is a list containing either 1 hadron, 2 hadrons  or 3 hadrons
                nwhdrns = []
                counter = 0
                if self.tm == 0:
                    statstic_hadrons = reversed(statstic_hadrons0)
                else:
                    statstic_hadrons = statstic_hadrons0
                for hadron in statstic_hadrons:
# we take now each hadron of the type hdrn and make out  of  it  a  hadron
# that lives in  a   specific    time   slice,  i.e. an OpTimeSlice-object
                    nwhdrns.append(hdrn_ontime(self.tm, counter , hadron))
                    counter += 1
                stntme[sprpstncntr] = nwhdrns
                sprpstncntr += 1
        else:
            raise TypeError(f"Undefined type of states")
        return stntme
    def organizeQ(self, grassmann):
# in this methods we rewrite the hadrons in  stntme  in  terms  of  quarks
        quarks_on_time   = {}
        number_of_quarks = []
        sp0 = self.organizeH()
# that lives in  a   specific    time   slice,  i.e. an OpTimeSlice-object
# in sp0 we have the map of      hadrons,       where       each       key  
# corresponds            to    a  superposition, i.e. to a line of hadrons
        for vp0 in sp0:
            line_of_hadrons = sp0[vp0]
# each term in line_of_hadrons corresponds to a hadron, i.e. a hdrn-object
            line_of_quarks = []
            for hadron in line_of_hadrons:
# we take each hadron in the line, we start with 0, its quarks will     be
# numbered as q1, q2, q3-> 0 + 1, 0 +2, 0+3. For the next hadron we   need
# to know   how    many    quarks     we     already     have      behind!
                quarks = hadron.gqrks(grassmann + len(line_of_quarks))
                line_of_quarks.extend(quarks)
# we increase fnl_qrk_nmbr by the number of the quarks   aleady    behind!
# make   a  list of the quarks and add it as a quark line to the final map
            quarks_on_time[vp0] = line_of_quarks
# quarks_on_time[vp0] corresponds to the hadrons   in   superposition-term
# of number "vp0"     written     in     terms     of     their     quarks
            #print("len(line_of_quarks)= ", len(line_of_quarks))
            #for line in quarks_on_time:
            #    print("line = ", line)
            #    print("The quarks are numbered as")
            #    for quark in quarks_on_time[line]:
            #        print(quark.gnmbr(), quark.gflvr())
            number_of_quarks.append(len(line_of_quarks))
        for nr1 in number_of_quarks:
            for nr2 in number_of_quarks:
                if nr1 != nr2:
                    print("You have a superposition of quarks")
                    print(" with different number of quarks in each term")
                    raise TypeError(f"Error!")
        return [quarks_on_time, number_of_quarks[0]]
# at the end we obtain a map of a superposition of quarks, which  will  be
# later contracted with each others/other sets of hadrons on  time  slices
    def organizeq_qb(self, grassmann):
# the next step is   naturally  to organize the quarks in "quarks_on_time"
# according to their flavor and wheather they are in bar  or  not  in  bar
# this is taken care     of        in the        class        organizeq_qb
        sp1 = self.organizeQ(grassmann)[0]
        nr_of_qrks = self.organizeQ(grassmann)[1]
        spf = {}
        counter = 0
# at the end, the map spf contains all superpositions,  each superposition
# is splitted into a map corresponding  to  the  flavor  structure  of  it
        for line_of_quarks in sp1:
            flavor = {}
            for quark in sp1[line_of_quarks]:
# this loop is to extract the existing flavors in each line   of    quarks
                flavor[quark.gflvr()] = []
            for quark in sp1[line_of_quarks]:
# now we insert into each existing flavor all quarks corresponding  to  it
                flavor[quark.gflvr()].append(quark)
            spf[counter] = flavor
            counter += 1
        return [spf, nr_of_qrks]
# now we give a list of containing the map spf and the  number  of  quarks
# nr_of_qrks is needed to give the correct ordering of quarks in the total
# operator, whose quarks are to be contracted     with     each     others
    def __mul__(self, other):
# define a product between operators living on time slices. This is needed
# since the operator which we want to contract is made  out  of  operators
# living on sink, source and/or in currents. That is we need a  symstamtic
# product rule between these operators on time. What is important here  is
# the ordering, the number grassmann must always be correctly obtained and
# forwarded. This        is         done          as              follows:
        if isinstance(other, OpTimeSlice):
# self * other-> number of quarks from self must  be  forwarded  to  other
            qrks_on_time1 = self.organizeq_qb(0)
# qrks_on_time1 = [map of organized flavors, number of existing quarks nr]
            nr            = self.organizeq_qb(0)[1]
# now       we          forward           nr              to         other
            qrks_on_time2 = other.organizeq_qb(nr)
            return wicktract(*(qrks_on_time1, qrks_on_time2))
# In general, two hadron states living in time   will   always  produce  a
# wicktract-type object. In case we have three states multiplied, or  more
# O1 * O2 * O3 * O4 * ... = wicktract(O1, O2) * O3 * O4 = wicktract(O1,..)
    def __rmul__(self, other):
        if isinstance(other, wicktract):
            sp0 = other.gqrks_on_time()[-1]
            nr  = sp0[1]
# sp0 is the last set in wicktract containing the map and length of quarks
            qrks_on_time1 = other.gqrks_on_time()
# qrks_on_time1       is       the    total   list  of  maps  and  lengths
            qrks_on_time2 = self.organizeq_qb(nr)
# qrks_on_time2 is the list of map and length of the  self  but  with  the
# grassmann length nr    needed    to  give the quarks in correct ordering
            qrks_on_time  = qrks_on_time1 + qrks_on_time2
# qrks_on_time  is    the    new    input    of    the    wicktract-object
            return wicktract(*qrks_on_time)
        else:
            raise TypeError(f"Error: Undefined product with quarks living in time!")



class wicktract:
    def __init__(self, *qrks_on_time):
# as explained above, qrks_on_time = [flavor map, length    of the quarks]
        self.qrks_on_time = qrks_on_time
    def gqrks_on_time(self):
        return list(self.qrks_on_time)
    def __mul__(self, other):
# qrks_on_time  is    the    new    input    of    the    wicktract-object
# as explained above, a wicktract-object can appear only on  the left-hand
# side of a product, so we will not need  a      def __rmul__(self, other)
        if isinstance(other, OpTimeSlice):
            sp0 = self.gqrks_on_time()[-1]
            nr  = sp0[1]
# sp0 is the last set in wicktract containing the map and length of quarks
            qrks_on_time1 = self.gqrks_on_time()
# qrks_on_time1       is       the    total   list  of  maps  and  lengths
            qrks_on_time2 = other.organizeq_qb(nr)
# qrks_on_time2 is the list of map and length of the  self  but  with  the
# grassmann length nr    needed    to  give the quarks in correct ordering
            qrks_on_time  = qrks_on_time1 + qrks_on_time2
# qrks_on_time  is    the    new    input    of    the    wicktract-object
            return wicktract(*qrks_on_time)
        else:
            raise TypeError(f"Error: Undefined product with quarks living in time!")
    def extract_maps(self):
# extract_maps has the output:[  {0: {flvrs:[], ...}, 1: {flvrs:[], ...}},
#                      {0: {flvrs:[], ...}, 1: {flvrs:[], ...}}, ...     ]
        list_of_maps = []
        for map_number in self.gqrks_on_time():
            list_of_maps.append(map_number[0])
        return list_of_maps
    def super_position_of_maps(self):
# the maps in the output of extract_maps are multiplied with each   others
# in this method we perform the multiplication and create a  superposition
# of multiplied maps with each others. First we define the       following
        def quark_lines_multiplier(line1, line2):
# line1 and line2 are   quark   lines  (from above)  that  are  multiplied
# with                           each                               others
# i.e. line1 is of the form {'flavor_1':[quarks], 'flavor_2':[quarks],...}
            multiplied_quark_line = {}
            for flavor1 in line1:
                if flavor1 in line2:
                    multiplied_quark_line[flavor1] = line1[flavor1] + line2[flavor1]
                else:
                    multiplied_quark_line[flavor1] = line1[flavor1]
            for flavor2 in line2:
                if flavor2 not in multiplied_quark_line:
                    multiplied_quark_line[flavor2] = line2[flavor2]
            return multiplied_quark_line
        def maps_lines_multiplier(map1, map2):
# map1 and map2 are maps containing quark lines (from above) i.e. mapi is
# of the form {0: {'flavor_1':[quarks], 'flavor_2':[quarks],...}        ,
#             1: {'flavor_3':[quarks], 'flavor_4':[quarks],...}         ,
#                                                              .........}
            fnl_mp = {}
            counter   = 0
            for nmbr1 in map1:
                for nmbr2 in map2:
                    fnl_mp[counter] = quark_lines_multiplier(map1[nmbr1], map2[nmbr2])
                    counter += 1
            return fnl_mp
# the final result of maps_lines_multiplier is a map, that contains a map
# coming from multiplying two maps with each others. The length of   this
# final map is equal to the product of the lengths of the two input  maps
        sp0   = self.extract_maps()
        karl  = len(sp0)
        if karl == 2:
            return maps_lines_multiplier(sp0[0], sp0[1])
        elif karl == 3:
# multiply              the           first            two           maps:
            frstwmps = maps_lines_multiplier(sp0[0], sp0[1])
# multiply             the        first      two  maps with the last  one:
            return maps_lines_multiplier(frstwmps, sp0[2])
        elif karl == 4:
# multiply the first two and the last   two   maps   with   each   others:
            frstwmps = maps_lines_multiplier(sp0[0], sp0[1])
            lstwmps = maps_lines_multiplier(sp0[2], sp0[3])
            return maps_lines_multiplier(frstwmps,lstwmps)
        elif karl == 5:
# multiply the first two and the last   two   maps   with   each   others:
            frstwmps = maps_lines_multiplier(sp0[0], sp0[1])
            nxtwmps = maps_lines_multiplier(sp0[2], sp0[3])
            flmap = maps_lines_multiplier(frstwmps,nxtwmps)
            return maps_lines_multiplier(flmap, sp0[4])
        else:
            raise TypeError("Error: Current version handels only up to five operators living in different time slices")

    def final_super_position_of_maps(self):
# filter now the list, to see if the result might be zero or not, in case
# not enough quarks   can     be      contracted   with    each    others
        sp0 = self.super_position_of_maps()
        nmbrfsprpstn = [nr for nr in sp0]
        for i in nmbrfsprpstn:
            to_break = False
            for flvr in sp0[i]:
                if to_break:
                    break
# if the line was already deleted, then move to     the     next     line
                if flvr[-1] == 'B':
# if flavor is a bar, look and the unbared quarks and see if  they  exist
                    if flvr[0] not in sp0[i]:
# if they do not exist, delete then the quark  line,  since  it  vanishes
                        del sp0[i]
                        to_break = True
                        continue
                    else:
# if they exist, check if the quarks number in bar and unbared quarks are
# equal to   each  others, if    not, delete        the        quark line
                        if len(sp0[i][flvr[0]]) != len(sp0[i][flvr]):
                            del sp0[i]
                            to_break = True
                            continue
                else:
                    nflvr = flvr + 'B'
                    if nflvr not in sp0[i]:
                        del sp0[i]
                        to_break = True
                        continue
                    else:
                        if len(sp0[i][flvr]) != len(sp0[i][nflvr]):
                            del sp0[i]
                            to_break = True
                            continue
# now sp0 contains a map of superposition, whose quarks quarks all can be
# contracted with each others and all are unique. Now we are ready     to
# perform the        most        important        step:     Contractions!
        return sp0
    def Laudtracto(self):
        sp1 = self.final_super_position_of_maps()
        final_result = []
        for sr_position in sp1:
            final_result.append(creatograms(sp1[sr_position]))
        generated_diagrams = 0
        for diagram in final_result:
            generated_diagrams += diagram
        return generated_diagrams



class qrk_ontime:
# a class which takes quarks  and  associates  time  and  number  to  them
# by time is meant  sink, source or current/s, while the number stands for
# their position in the contraction  list,  this  position  is  needed  to
# sepcify    the     sign      coming      from the      Grassmann-Algebra
# hdrn_n stands for the number    of    the    hadron    they    come from
    def __init__(self, hdrn_ontime, nmbr, quark):
        self.hdrn_ontime = hdrn_ontime
        self.tm          = self.hdrn_ontime.gtm()
        self.nmbr        = nmbr
        self.hdrn_n      = self.hdrn_ontime.gnmbr()
        self.quark       = quark
# tm represents the time, nmbr for the  position  in  the  final  operator
# hdrn_n represents the number of the hadron   in    the    final   result
# quark is a qrk-typed object, from which many  properties  are  extracted
    def gtm(self):
        return self.tm
    def gnmbr(self):
        return self.nmbr
    def ghdrn_n(self):
        return self.hdrn_n
    def gquark(self):
        return self.quark
    def gff(self):
        return (self.gquark()).gff()
    def ghdrn_t(self):
        return (self.gquark()).ghdrn_t()
    def gmntm(self):
        return (self.gquark()).gmntm()
    def gflvr(self):
        return (self.gquark()).gflvr()
    def gqrk_hdrn_p(self):
        return (self.gquark()).gqrk_hdrn_p()
    def ghdrn_ontime(self):
        return self.hdrn_ontime
    def gallprp(self):
        oldprp = [self.ghdrn_t(), self.gmntm(), self.gflvr(), self.gqrk_hdrn_p()]
        nwprp  = [self.gtm(), self.ghdrn_n(), self.gnmbr()]
        return oldprp + nwprp
    def __eq__(self, other):
# two   quarks   on   time are equal, if all their properties are the same
        return isinstance(other, qrk_ontime) and (self.gallprp() == other.gallprp)
class hdrn_ontime:
# a class which takes hadrons and  associates  time  and  nmbr    to  them
# the time stands for sink, source or current, while the nmbr   stands for
# their position in the contraction  list,  this  position  is  needed  to
# sepcify the sign of the diagram  due    to    the      Grassmann-Algebra
    def __init__(self, tm, nmbr, hadron):
        self.tm     = tm
        self.nmbr   = nmbr
        self.hadron = hadron
    def gtm(self):
        return self.tm
    def gnmbr(self):
        return self.nmbr
    def ghdrn(self):
        return self.hdrn
    def gnqrks(self):
# this is needed to determine the correct sign coming from the   grassmann
        return len((self.hadron).O())
    def gqrks(self, counter):
# this generates the version    of     the     quarks    within the hadron
# that        exists           on          the          time     slice  tm
        qrk_list = []
        for i, quark in enumerate((self.hadron).O()):
            qrk_list.append(qrk_ontime(self, counter + i, quark))
        return qrk_list
### Untill here all seems logic
