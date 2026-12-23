import assert from 'node:assert/strict';
import { test } from 'node:test';
import { filled } from '../src/lib/noi-dung.ts';

test('nhận ra chỗ chưa có nội dung', () => {
  assert.equal(filled('[SỐ VĂN PHÒNG]'), false);
  assert.equal(filled('Nên báo trước [SỐ THÁNG] tháng'), false);
  assert.equal(filled('[ĐỊA CHỈ NHÀ THỜ]'), false);
  assert.equal(filled('Trảng Bom', '[GIỜ MỞ CỬA]'), false);
  assert.equal(filled(''), false);
  assert.equal(filled('Trảng Bom', 'Thứ Hai [nghỉ]'), true);
});
