## Algorithme de Metropolis Hastings

""" 
Stochastic processus class, ENSAE 2025 

The objctve of the algorithm is to generate a Markov Chain (Xt)t with a π - reversible transition matrix P. 
i.e. for all i,j in our state space E (where Xt takes its value), π(i)*P(i,j) = π(j)*P(j,i)

We use a dummy transition matrix Q that we know how to simulate. Like uniform proba using a uniform distribution. 
We then simulate a realisation z of a markov chain (Zt) with that transition matrix Q.
We simulate a realisation u of a uniform distribution on [0,1].
Posing Xt-1 = x, we compute Xt : z if u ≤ min(1, π(z)Q(z,x)/ π(x)Q(x,z)); x otherwise

"""

import random 
SIZE = 10 # size of E 
SIZE2 = 10 #lenght of the sequence (Xt)

#define E, space of state of (Xt)
E = [i for i in range(SIZE)]

#define X0, fixed or with a initial law 
x0 = 7
X = [x0]

#define π
def gen_line_p() : 
    l = [random.randint(0,100) for i in range(SIZE)]
    l = [round(i/sum(l),2) for i in l]
    if sum(l) != 1 : 
        d = 1-sum(l)
        for i in range (len(l)) : 
            if l[i] >= d : 
                l[i]= round(l[i]+d,2)
                break 
    return l 




#build Q 
def get_Q():
    return [gen_line_p()for i in range(SIZE)]
#print(Q)

#draw z
def get_z(Q) :
    l = Q[X[-1]] #line of Q corresponding to the last value available of X, probas to go from that value to each other value of the E space  
    r = random.random()
    s = 0
    for i in range(SIZE) : 
        s += l[i]
        if r <= s : 
            return i
        
#draw u 
def get_u() :
    return random.random() #random between 0 and 1 included

#compute xt
def get_cond(pi,Q,u,z):
    x = X[-1]
    p1 = pi[z]*Q[z][x]
    p2 = pi[x]*Q[x][z]
    if u <= min(1,p1/p2): 
        return z
    return x 

def __main__() : 
    pi = gen_line_p()
    Q = get_Q()
    for i in range(SIZE2) :
        z = get_z(Q)
        u = get_u()
        x = get_cond(pi,Q,u,z)
        X.append(x)
    
    return X

def check():
    """
    check that the sequence has a pi - reversible transition matrix P """

print(__main__())