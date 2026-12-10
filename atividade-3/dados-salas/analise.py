import json, math, sys
from scipy import stats
d = json.load(open(sys.argv[1]))
P = {p['id']: p['apelido'] for p in d['participantes'].values()}
R = d['respondentes']
EXCLUIDO = sys.argv[2] if len(sys.argv) > 2 else 'alpha'
ALPHA = next(k for k, v in P.items() if v == EXCLUIDO)

def nome(rid):
    r = R[rid]
    return ('H:' + P[r['participante_id']]) if r['tipo'] == 'humano' else ('A:' + r['persona']['nome'])

def wilson(k, n, z=1.96):
    if n == 0: return (float('nan'),) * 2
    p = k / n; den = 1 + z*z/n
    c = (p + z*z/(2*n)) / den; h = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n)) / den
    return c - h, c + h

def dprime(hr, far, nA, nH):
    hr = min(max(hr, 0.5/nA), 1-0.5/nA); far = min(max(far, 0.5/nH), 1-0.5/nH)
    return stats.norm.ppf(hr) - stats.norm.ppf(far)

def resumo(js, titulo):
    ag = [j for j in js if R[j['respondente_id']]['tipo'] == 'agente']
    hu = [j for j in js if R[j['respondente_id']]['tipo'] == 'humano']
    pegos = sum(j['veredito'] == 'maquina' for j in ag)
    acus = sum(j['veredito'] == 'maquina' for j in hu)
    ac = pegos + (len(hu) - acus); n = len(js)
    base = max(len(ag), len(hu)) / n
    bt = stats.binomtest(ac, n, 0.5)
    bt_up = stats.binomtest(ac, n, 0.5, alternative='greater')
    fis = stats.fisher_exact([[pegos, len(ag)-pegos], [acus, len(hu)-acus]])
    print(f'## {titulo}')
    print(f' vereditos={n} acertos={ac} ({ac/n:.1%}) IC95 Wilson={tuple(round(x,3) for x in wilson(ac,n))} regua={base:.0%}')
    print(f' binom bicaudal p={bt.pvalue:.3f}  unicaudal(>50%) p={bt_up.pvalue:.3f}')
    print(f' agentes pegos {pegos}/{len(ag)} ({pegos/len(ag):.1%}) IC={tuple(round(x,3) for x in wilson(pegos,len(ag)))}')
    print(f' humanos acusados {acus}/{len(hu)} ({acus/len(hu):.1%}) IC={tuple(round(x,3) for x in wilson(acus,len(hu)))}')
    print(f' votos maquina total {pegos+acus}/{n}  fisher OR={fis.statistic:.2f} p={fis.pvalue:.3f}  dprime={dprime(pegos/len(ag), acus/len(hu), len(ag), len(hu)):.2f}')
    return dict(n=n, ac=ac, pegos=pegos, nag=len(ag), acus=acus, nhu=len(hu))

J = d['julgamentos']
resumo(J, 'Sala completa')
semA = [j for j in J if j['juiz_id'] != ALPHA]
resumo(semA, f'Sem {EXCLUIDO} como juiz')
estrito = [j for j in semA if R[j['respondente_id']].get('participante_id') != ALPHA]
resumo(estrito, f'Sem {EXCLUIDO} como juiz e como respondente')
resumo([j for j in J if j['juiz_id'] == ALPHA], f'So {EXCLUIDO}')

print('\n## Por juiz')
for pid, ap in P.items():
    js = [j for j in J if j['juiz_id'] == pid]
    ag = [j for j in js if R[j['respondente_id']]['tipo'] == 'agente']; hu = [j for j in js if R[j['respondente_id']]['tipo'] == 'humano']
    pg = sum(j['veredito']=='maquina' for j in ag); ac = sum(j['veredito']=='maquina' for j in hu)
    print(f' {ap:7} acertos {pg+len(hu)-ac}/{len(js)}  agentes pegos {pg}/{len(ag)}  humanos acusados {ac}/{len(hu)}  votos maquina {pg+ac}')

print(f'\n## Por respondente (completo | sem {EXCLUIDO} como juiz)')
for rid in R:
    js = [j for j in J if j['respondente_id'] == rid]; js2 = [j for j in js if j['juiz_id'] != ALPHA]
    m = sum(j['veredito']=='maquina' for j in js); m2 = sum(j['veredito']=='maquina' for j in js2)
    print(f' {nome(rid):14} cartao {R[rid]["rotulo"]}  maquina {m}/{len(js)} | {m2}/{len(js2)}  custo {R[rid]["custo_usd"]} s {R[rid]["segundos"]}')

print('\n## Pistas (todas as acusações)')
Q = {q['id']: q['texto'] for q in d['perguntas']}
from collections import defaultdict
pista = defaultdict(lambda: [0,0,0,0])
for j in J:
    if j['veredito']=='maquina':
        certo = R[j['respondente_id']]['tipo']=='agente'
        idx = (0 if certo else 1) + (0 if j['juiz_id']!=ALPHA else 2)
        pista[j['pista_id']][idx]+=1
for q, v in pista.items():
    print(f' {Q.get(q,"(sem pista)")[:55]:55} agente pego {v[0]}+{v[2]}({EXCLUIDO})  humano acusado {v[1]}+{v[3]}({EXCLUIDO})')
print('maquina sem pista', sum(1 for j in J if j['veredito']=='maquina' and not j['pista_id']), ' humano com pista', sum(1 for j in J if j['veredito']=='humano' and j['pista_id']))

ag = [r for r in R.values() if r['tipo']=='agente']
print('\ncusto total agentes', round(sum(r['custo_usd'] for r in ag),4), 'medio', round(sum(r['custo_usd'] for r in ag)/len(ag),4), 'seg medio', round(sum(r['segundos'] for r in ag)/len(ag),2))
def comp(rs):
    out=[]
    for r in rs:
        for qid in d['ordem_perguntas']:
            out.append(r['respostas'][qid])
    return out
for tipo in ['agente','humano']:
    rs=[r for r in R.values() if r['tipo']==tipo]
    a=comp(rs)
    pal=[len(x.split()) for x in a]
    acento=sum(any(c in x for c in 'áéíóúâêôãõç') for x in a)
    maius=sum(x[:1].isupper() for x in a)
    ponto=sum(x.rstrip().endswith('.') for x in a)
    print(tipo, 'respostas',len(a),'palavras media',round(sum(pal)/len(pal),2),'mediana',sorted(pal)[len(pal)//2],'max',max(pal),'com acento',acento,'inicia maiuscula',maius,'termina ponto',ponto)
    q6=[r['respostas']['q-6f405d80'] for r in rs]; print('  bug:',[len(x.split()) for x in q6])
