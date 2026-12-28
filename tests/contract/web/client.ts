import { provideHttpClient } from '@angular/common/http';
import { HttpTestingController, provideHttpClientTesting } from '@angular/common/http/testing';
import { inject } from '@angular/core';
import { DeploymentsService, provideApiConfiguration, type DeploymentList, type Problem, type Operation } from './generated/public-api';

const origin = 'https://mandor.invalid';
export const labHttp = [provideHttpClient(), provideHttpClientTesting(), provideApiConfiguration(origin)];

export function labDiagnosis() {
  const api = inject(DeploymentsService);
  const http = inject(HttpTestingController);
  const url = origin + '/lab/private/deployments';
  const deployments: DeploymentList = {
    items: [{
      traffic: 0, stale: true,
      diagnosis: { code: 'STALE', evidence: ['sample'], next_action: 'refresh', observed_at: '2026-01-01T00:00:00Z' }
    }]
  };
  const accepted: Operation = { operation_id: 'sample' };
  const problem: Problem = {
    code: 'STALE', message: 'Lab', request_id: 'sample', field_errors: {}, retryable: true
  };

  let result = '';
  api.listDeployments().subscribe(({ items }) => {
    const sample = items[0];
    result = `${sample.diagnosis.code} ${sample.traffic} ${sample.stale}`;
  });
  http.expectOne({ method: 'GET', url }).flush(deployments);
  api.createDeployment$Response().subscribe(response => {
    result += ` ${response.status} ${response.body.operation_id}`;
  });
  http.expectOne({ method: 'POST', url }).flush(accepted, { status: 202, statusText: 'Accepted' });
  api.listDeployments().subscribe({ error: response => {
    result += ` ${response.status} ${response.error.retryable}`;
  } });
  http.expectOne({ method: 'GET', url }).flush(problem, { status: 503, statusText: 'Unavailable' });
  http.verify();
  return result;
}
