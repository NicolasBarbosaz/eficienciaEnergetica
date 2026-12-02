'use client';

import { useQuery } from '@tanstack/react-query';

import { chamar, TIMEOUT_LEITURA_LONGO_MS } from '@/api/cliente';
import type { PrevisaoProximoMes } from '@/api/tipos';

export const CHAVE_PREVISAO = ['previsao'] as const;

export function usePrevisao() {
  return useQuery<PrevisaoProximoMes>({
    queryKey: CHAVE_PREVISAO,
    queryFn: () =>
      chamar<PrevisaoProximoMes>('/previsao/proximo-mes', {
        timeoutMs: TIMEOUT_LEITURA_LONGO_MS,
      }),
    // A previsão com modelo real leva alguns segundos; vale cachear por mais tempo.
    staleTime: 60_000,
  });
}
