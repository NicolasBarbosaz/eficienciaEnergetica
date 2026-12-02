'use client';

import { useQuery } from '@tanstack/react-query';

import { chamar, TIMEOUT_LEITURA_LONGO_MS } from '@/api/cliente';
import type {
  AnaliseResumo,
  ContratoIdeal,
  MapaPicos,
  PicoMensal,
  Recomendacao,
} from '@/api/tipos';

export const CHAVE_ANALISE = ['analise'] as const;

export function useAnaliseResumo() {
  return useQuery<AnaliseResumo>({
    queryKey: [...CHAVE_ANALISE, 'resumo'],
    queryFn: () =>
      chamar<AnaliseResumo>('/analise/resumo', { timeoutMs: TIMEOUT_LEITURA_LONGO_MS }),
  });
}

export function usePicosMensais() {
  return useQuery<PicoMensal[]>({
    queryKey: [...CHAVE_ANALISE, 'picos-mensais'],
    queryFn: () =>
      chamar<PicoMensal[]>('/analise/picos-mensais', { timeoutMs: TIMEOUT_LEITURA_LONGO_MS }),
  });
}

export function useMapaPicos() {
  return useQuery<MapaPicos>({
    queryKey: [...CHAVE_ANALISE, 'mapa-picos'],
    queryFn: () =>
      chamar<MapaPicos>('/analise/mapa-picos', { timeoutMs: TIMEOUT_LEITURA_LONGO_MS }),
  });
}

export function useRecomendacoes() {
  return useQuery<Recomendacao[]>({
    queryKey: [...CHAVE_ANALISE, 'recomendacoes'],
    queryFn: () =>
      chamar<Recomendacao[]>('/analise/recomendacoes', { timeoutMs: TIMEOUT_LEITURA_LONGO_MS }),
  });
}

export function useContratoIdeal() {
  return useQuery<ContratoIdeal>({
    queryKey: [...CHAVE_ANALISE, 'contrato-ideal'],
    queryFn: () =>
      chamar<ContratoIdeal>('/analise/contrato-ideal', { timeoutMs: TIMEOUT_LEITURA_LONGO_MS }),
  });
}
