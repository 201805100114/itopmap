import axios from '@/utils/axios';
import type { OptionItem } from './types/option';

export async function getExtractTargets(): Promise<OptionItem[]> {
  const res = await axios.get<OptionItem[]>('/extract-targets');
  return res.data;
}

export async function getExtractModels(): Promise<OptionItem[]> {
    const res = await axios.get<OptionItem[]>('/extract-models');
    return res.data;
}

export async function getAttentionMechanisms(): Promise<OptionItem[]> {
    const res = await axios.get<OptionItem[]>('/attention-mechanisms');
    return res.data;
}

export async function getCnnModels(): Promise<OptionItem[]> {
    const res = await axios.get<OptionItem[]>('/cnn-models');
    return res.data;
}