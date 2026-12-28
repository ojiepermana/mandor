import { Component } from '@angular/core';
import { ButtonComponent } from '@ojiepermana/angular/component/button';
import { DialogComponent } from '@ojiepermana/angular/component/dialog';
import { TableComponent } from '@ojiepermana/angular/component/table';
import { InputComponent } from '@ojiepermana/angular/component/input';
import { ChartContainer } from '@ojiepermana/angular/chart/core';
import { BarChart } from '@ojiepermana/angular/chart/bar';
import { LineChart } from '@ojiepermana/angular/chart/line';

@Component({
  selector: 'lab-controls',
  imports: [ButtonComponent, DialogComponent, TableComponent, InputComponent, ChartContainer, BarChart, LineChart],
  template: `
    <button Button>Mandor</button>
    <Dialog></Dialog>
    <input Input aria-label="Filter" />
    <div Table><table><tr><td>0</td></tr></table></div>
    <Chart [config]="config">
      <ChartBar [data]="records" xKey="time" />
    </Chart>
    <Chart [config]="config">
      <ChartLine [data]="records" xKey="time" />
    </Chart>
  `
})
export class Controls {
  config = { count: { label: 'Count', color: 'var(--chart-1)' } };
  records = [{time: '12:00', count: 0}, {time: '12:01', count: 1}];
}
