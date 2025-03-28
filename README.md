# ⭐ How to define Operators ⭐

All operators are constructed from single hadron operators. To define a state, the first step is to break it down into hadrons. After that, the hadrons are combined with each other—either by multiplying or adding them—depending on the nature of the state.

A single hadron operator O with momentum p is generally defined as:  
O = n * q1 * q2 * q3,  

where:  
- n is a numerical coefficient,  
- q1, q2, and q3 are quarks from the set {u, ub, d, db, s, sb, c, cb}.  

This operator can be written as:  
O = hdrn(n, 'name_of_the_hadron', p, q1, q2, q3)  

For mesons, which consist of only two quarks, q3 is not needed.  

If multiple single-hadron operators are defined, e.g., O1, O2, O3, and O4,  
they can be combined in various ways. Examples:  

- 4 * O1 * O2 - 7 * O3 * O4  
- O1 + O2 + O3  
- O1 * O2  

These combinations allow for different constructions of hadron operators.  
 



# ⭐ Defined Hadron operators ⭐
**Δ⁺⁺** = Delta(3/2)
**Δ⁺** = Delta(1/2)
**Δ⁰** = Delta(-1/2)
**Δ⁻** = Delta(-3/2)

**N⁺** = Nucleon(1/2)
**N⁰** = Nucleon(-1/2)


**Σ⁺** = Sigma(1)
**Σ⁰** = Sigma(0)
**Σ⁻** = Sigma(-1)


**Ξ⁰** = Xi(1)
**Ξ⁻** = Xi(-1)


**Λ⁰** = Lambda(),



**Ω⁻** = Omega(),



**π⁺** = Pion('+'),
**π⁰** = Pion(0),
**π⁻** = Pion('-'),




**D+** = DMeson('+')
**D0** = DMeson(0)
**D-** = DMeson('-')


**K+** = Kaon('+')
**K0** = Kaon(0)
**K-** = Kaon('-')

# ⭐ bar of an operator ⭐

To obtain a general state of hadrons **O** in bar (i.e. to obtain **OB**), do the following:
**OB** = bar(**O**)



# ⭐ Operators with momentum ⭐

Momentum can be added to any operators by inserting it simply as an argument, e.g., if we wan to consider a proton with momentum 5, we define:

Nucleon(1/2, 5)

Or if we want to consider a Lambda with momentum -10, we define:

Lambda(-10)





# ⭐ Performing the contractions ⭐

# ⭐ 1. Step ⭐

Define the operators, e.g., 

O1    = Nucleon(1/2) *  Delta(3/2)


J     = Pion('+') * Pion('-')


O2    = bar(O1)

# ⭐ 2. Step ⭐


Put the defined operators on the corresponding time slices, 0 for source, 1 for sink, 2 for the first current and 3 for the second currents(the currents do not have to be there, but sink and source must always be given). This is achieved, e.g.,  as follows:


O1_ontime  = OpTimeSlice(0, O1)


O2_ontime  = OpTimeSlice(1, O2)


J_ontime   = OpTimeSlice(2, J)

As next define the correlator in the order you want to be in, i.e.:


Correlator = O2_ontime * J_ontime * O1_ontime


# ⭐ 3. Step ⭐
The contractions are then obtained by calling the attribute .Laudtracto() in the correlator (Laudtracto = Laudas + Contraction). That is, as follows:

Result = Correlator.Laudtracto()


Result contains now all diagrams, simplified in the most possible way.



# ⭐ 4. and final Step ⭐

To see the results saved in Result we go through each diagram saved in Result and call the attribute bulavision() (bulavision = bulava + vision), as follows:


   for diagram in Result:
    diagram.bulavision()
    
